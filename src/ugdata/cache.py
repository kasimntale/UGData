"""Content-addressed storage of byte-for-byte verified artifacts."""

import hashlib
import os
import sys
import time
from collections.abc import Iterator, Mapping
from contextlib import contextmanager
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import BinaryIO

from .adapters import SourceAdapter
from .errors import CacheError, ChecksumError, OfflineError, SourceError
from .metadata import Retrieval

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


def _open_for_verification(path: Path) -> BinaryIO:
    # On Windows a racing rename can briefly deny a reader access even after
    # the destination exists. Persistent access errors still reach the caller.
    for delay in (0.005, 0.015, 0.035):
        try:
            return path.open("rb")
        except PermissionError:
            if os.name != "nt":
                raise
            time.sleep(delay)
    return path.open("rb")


def verify_file(path: Path, expected: str, *, max_bytes: int | None = None) -> None:
    """Check a local object's byte limit and content address."""
    digest = hashlib.sha256()
    with _open_for_verification(path) as artifact:
        if max_bytes is not None and os.fstat(artifact.fileno()).st_size > max_bytes:
            raise ChecksumError("Cached artifact exceeds size limit")
        while chunk := artifact.read(_CHUNK):
            digest.update(chunk)
    if digest.hexdigest() != expected:
        raise ChecksumError(f"Artifact at {path} differs from expected SHA-256 {expected}")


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
        if path.exists():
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
            with NamedTemporaryFile(dir=root, delete=False) as target:
                temporary = Path(target.name)
                with _source_errors(retrieval), adapter.open(retrieval) as source:
                    _copy(source, target, max_bytes)
            verify_file(temporary, expected, max_bytes=max_bytes)
            try:
                temporary.rename(path)
            except FileExistsError:
                # Windows rename leaves a concurrent writer's completed file in place.
                verify_file(path, expected, max_bytes=max_bytes)
            except PermissionError:
                if os.name != "nt" or not path.exists():
                    raise
                verify_file(path, expected, max_bytes=max_bytes)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
    except OSError as exc:
        raise CacheError(f"Cannot access cache at {root}") from exc
    return path
