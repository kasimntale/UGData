"""Content-addressed storage of byte-for-byte verified artifacts."""

import hashlib
import os
import stat
import sys
import time
from collections.abc import Iterator, Mapping
from contextlib import contextmanager
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import BinaryIO

from .adapters import SourceAdapter
from .errors import CacheError, ChecksumError, OfflineError, SourceError
from .https import DEFAULT_MAX_BYTES
from .metadata import Retrieval
from .publication import publish_new
from .registry import DatasetRegistry

_CHUNK = 1024 * 1024


def default_cache_dir() -> Path:
    """Resolve the cache root, honoring UGDATA_CACHE_DIR first."""
    override = os.getenv("UGDATA_CACHE_DIR")
    if override:
        return Path(override).expanduser()
    if os.name == "nt":
        base = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
        return base / "ugdata" / "Cache"
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Caches" / "ugdata"
    return Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "ugdata"


def snapshot_dir() -> Path:
    """Resolve the retained-object archive independently of disposable caches."""
    override = os.getenv("UGDATA_SNAPSHOT_DIR")
    return Path(override).expanduser() if override else Path.home() / ".ugdata" / "snapshots"


@contextmanager
def _source_errors(retrieval: Retrieval) -> Iterator[None]:
    try:
        yield
    except (CacheError, SourceError):
        raise
    except Exception as exc:
        raise SourceError(f"Retrieval failed using {retrieval.adapter!r}") from exc


def _copy(source: BinaryIO, target: BinaryIO, max_bytes: int | None) -> None:
    size = 0
    while chunk := source.read(_CHUNK):
        size += len(chunk)
        if max_bytes is not None and size > max_bytes:
            raise SourceError("Source exceeds artifact size limit")
        try:
            target.write(chunk)
        except OSError as exc:
            raise CacheError("Could not write temporary artifact") from exc


def _regular(status: os.stat_result) -> bool:
    return stat.S_ISREG(status.st_mode) and not (
        getattr(status, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def has_object(path: Path) -> bool:
    """Inspect the digest entry itself, including dangling links."""
    try:
        status = path.lstat()
    except FileNotFoundError:
        return False
    if not _regular(status):
        raise CacheError(f"Expected a regular file without links or reparse points at {path}")
    return True


def open_object(path: Path) -> BinaryIO:
    """Read a regular object from a user-controlled storage directory."""
    before = path.lstat()
    if not _regular(before):
        raise CacheError(f"Unsafe object type at {path}")
    # On Windows a racing rename can briefly deny a reader access even after
    # the destination exists. Persistent access errors still reach the caller.
    if os.name == "nt":
        for delay in (0.005, 0.015, 0.035, None):
            try:
                stream = path.open("rb")
                break
            except PermissionError:
                if delay is None:
                    raise
                time.sleep(delay)
    else:
        flags = os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW
        stream = os.fdopen(os.open(path, flags), "rb")
    after = os.fstat(stream.fileno())
    if not _regular(after) or not os.path.samestat(before, after):
        stream.close()
        raise CacheError(f"Object changed while opening {path}")
    return stream


def verify_file(path: Path, expected: str, *, max_bytes: int | None = None) -> None:
    """Check a local object's byte limit and content address."""
    digest = hashlib.sha256()
    with open_object(path) as artifact:
        if max_bytes is not None and os.fstat(artifact.fileno()).st_size > max_bytes:
            raise ChecksumError("Cached artifact exceeds size limit")
        size = 0
        while chunk := artifact.read(_CHUNK):
            size += len(chunk)
            if max_bytes is not None and size > max_bytes:
                raise ChecksumError("Cached artifact exceeds size limit")
            digest.update(chunk)
    if digest.hexdigest() != expected:
        raise ChecksumError(f"Artifact at {path} differs from expected SHA-256 {expected}")


def read_release_bytes(path: Path, retrieval: Retrieval) -> bytes:
    """Hash the exact byte string a parser will consume, including after path replacement."""
    limit = _limit(retrieval)
    try:
        with open_object(path) as stream:
            size = os.fstat(stream.fileno()).st_size
            if limit is not None and size > limit:
                raise ChecksumError("Cached artifact exceeds size limit")
            data = stream.read(size + 1)
    except OSError as exc:
        raise CacheError(f"Could not read verified artifact {path}") from exc
    if len(data) != size or hashlib.sha256(data).hexdigest() != retrieval.sha256:
        raise ChecksumError(f"Parser input differs from the expected SHA-256 for {path}")
    return data


def materialize(
    retrieval: Retrieval,
    adapters: Mapping[str, SourceAdapter],
    root: Path,
    *,
    offline: bool = False,
    max_bytes: int | None = None,
) -> Path:
    """Verify an existing artifact or atomically install a verified replacement on a miss."""
    expected = retrieval.sha256
    path = root / expected
    temporary = None
    try:
        if has_object(path):
            verify_file(path, expected, max_bytes=max_bytes)
            return path
        if offline:
            raise OfflineError(f"Verified artifact {expected} is unavailable offline at {root}")
        root.mkdir(parents=True, exist_ok=True)
        try:
            adapter = adapters[retrieval.adapter]
        except KeyError:
            raise SourceError(f"No adapter registered for {retrieval.adapter!r}") from None
        try:
            with NamedTemporaryFile(dir=root, prefix=".ugdata-stage-", delete=False) as target:
                temporary = Path(target.name)
                with _source_errors(retrieval), adapter.open(retrieval) as source:
                    _copy(source, target, max_bytes)
                target.flush()
                os.fsync(target.fileno())
            verify_file(temporary, expected, max_bytes=max_bytes)
            try:
                publish_new(temporary, path)
            except FileExistsError:
                verify_file(path, expected, max_bytes=max_bytes)
            except PermissionError:
                if os.name != "nt" or not has_object(path):
                    raise
                verify_file(path, expected, max_bytes=max_bytes)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
    except OSError as exc:
        raise CacheError(f"Cannot access cache at {root}") from exc
    return path


def _catalog(registry: DatasetRegistry | None) -> DatasetRegistry:
    from .catalog import build_catalog

    return build_catalog() if registry is None else registry


def _records(registry: DatasetRegistry):
    for active in registry.list_datasets():
        for version in registry.versions(active.id):
            yield registry.info(active.id, version)


def _limit(retrieval: Retrieval) -> int | None:
    return DEFAULT_MAX_BYTES if retrieval.adapter in {"https", "wdi", "boundary-https"} else None


def _inventory(root: Path, records: list, verify: bool) -> dict:
    objects = {}
    releases = []
    for record in records:
        digest = record.retrieval.sha256
        if digest not in objects:
            path = root / digest
            size = 0
            try:
                status = path.lstat()
                if not _regular(status):
                    state = "unsafe"
                else:
                    size = status.st_size
                    state = "present"
                    if verify:
                        verify_file(path, digest, max_bytes=_limit(record.retrieval))
                        state = "verified"
            except FileNotFoundError:
                state = "missing"
            except ChecksumError:
                state = "corrupt"
            except (OSError, CacheError):
                state = "unreadable"
            objects[digest] = {"status": state, "bytes": size}
        releases.append({"dataset_id": record.id, "version": record.version, "sha256": digest})
    other = []
    try:
        for entry in sorted(root.iterdir()):
            if entry.name in objects:
                continue
            try:
                status = entry.lstat()
            except FileNotFoundError:
                continue  # concurrent writer completed its staging file
            other.append(
                {
                    "name": entry.name,
                    "bytes": status.st_size if _regular(status) else 0,
                    "kind": "staging" if entry.name.startswith(".ugdata-stage-") else "unmanaged",
                }
            )
    except FileNotFoundError:
        pass
    except OSError as exc:
        raise CacheError(f"Cannot inspect {root}") from exc
    return {
        "path": str(root),
        "registered_bytes": sum(item["bytes"] for item in objects.values()),
        "other_file_bytes": sum(item["bytes"] for item in other),
        "objects": objects,
        "releases": releases,
        "other_entries": other,
    }


def cache_report(
    *,
    cache_dir: Path | str | None = None,
    source_dir: Path | str | None = None,
    registry: DatasetRegistry | None = None,
    verify: bool = True,
) -> dict:
    """Inspect the disposable cache and retained store, optionally hashing registered files."""
    root = default_cache_dir() if cache_dir is None else Path(cache_dir)
    retained = snapshot_dir() if source_dir is None else Path(source_dir)
    records = list(_records(_catalog(registry)))
    return {
        "cache": _inventory(root, records, verify),
        "retained": _inventory(retained, records, verify),
    }


def _working_root(cache_dir: Path | str | None, retained: Path) -> Path:
    root = default_cache_dir() if cache_dir is None else Path(cache_dir)
    if root.resolve().is_relative_to(retained.resolve()):
        raise CacheError("Select a working cache outside the retained snapshot directory")
    return root


def remove_cached(
    dataset_id: str,
    version: str | None = None,
    *,
    cache_dir: Path | str | None = None,
    registry: DatasetRegistry | None = None,
    include_shared: bool = False,
) -> bool:
    """Remove only the selected working-cache object; return False if already absent."""
    catalog = _catalog(registry)
    record = catalog.info(dataset_id, version)
    root = _working_root(cache_dir, snapshot_dir())
    path = root / record.retrieval.sha256
    try:
        if not has_object(path):
            return False
        if not include_shared and any(
            r.retrieval.sha256 == path.name and (r.id, r.version) != (record.id, record.version)
            for r in _records(catalog)
        ):
            raise CacheError("Other reviewed releases share this object; pass include_shared=True")
        path.unlink()
    except FileNotFoundError:
        return False
    except OSError as exc:
        raise CacheError(f"Could not remove the selected cache object {path}") from exc
    return True


def recover_cache(
    dataset_id: str,
    version: str | None = None,
    *,
    cache_dir: Path | str | None = None,
    source_dir: Path | str | None = None,
    registry: DatasetRegistry | None = None,
) -> Path:
    """Explicitly restore missing or corrupt working bytes from a verified private copy."""
    record = _catalog(registry).info(dataset_id, version)
    retained = snapshot_dir() if source_dir is None else Path(source_dir)
    root = _working_root(cache_dir, snapshot_dir())
    if root.resolve().is_relative_to(retained.resolve()):
        raise CacheError("Recovery source and working cache must be distinct")
    digest = record.retrieval.sha256
    target, source = root / digest, retained / digest
    limit = _limit(record.retrieval)
    stage = None
    try:
        replace_corrupt = has_object(target)
        if replace_corrupt:
            try:
                verify_file(target, digest, max_bytes=limit)
                return target
            except ChecksumError:
                pass
        if not has_object(source):
            raise OfflineError(f"Cannot recover {dataset_id}@{record.version}: missing {source}")
        root.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=root, prefix=".ugdata-stage-", delete=False) as temp:
            stage = Path(temp.name)
            with open_object(source) as incoming:
                _copy(incoming, temp, limit)
            temp.flush()
            os.fsync(temp.fileno())
        verify_file(stage, digest, max_bytes=limit)
        if replace_corrupt:
            stage.replace(target)
        else:
            try:
                publish_new(stage, target)
            except FileExistsError:
                verify_file(target, digest, max_bytes=limit)
        return target
    except OSError as exc:
        raise CacheError(f"Could not recover cache object {target}") from exc
    finally:
        if stage is not None:
            stage.unlink(missing_ok=True)
