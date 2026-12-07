"""Portable private backups of reviewed releases, anchored to the installed catalog."""

import hashlib
import json
import os
import stat
import struct
from collections.abc import Sequence
from dataclasses import asdict
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory
from typing import BinaryIO
from zipfile import ZIP_STORED, BadZipFile, ZipFile, ZipInfo

from .cache import has_object, open_object, snapshot_dir, verify_file
from .catalog import build_catalog
from .errors import ChecksumError, DataFormatError, OfflineError
from .json_input import read_json
from .metadata import DatasetMetadata
from .publication import publish_new
from .registry import DatasetRegistry

_MAX_ARCHIVE = 64 * 1024 * 1024
_MAX_OBJECT = 8 * 1024 * 1024
_MAX_MANIFEST = 2 * 1024 * 1024
_MAX_ENTRIES = 513
_INDEX = "manifest.json"
_FOOTER = struct.Struct("<4s4H2LH")


def _member(name: str) -> ZipInfo:
    # Normalize ZIP metadata, including platform and timestamp, across backup hosts.
    member = ZipInfo(name)
    member.create_system = 3
    member.external_attr = (stat.S_IFREG | 0o600) << 16
    return member


def _manifest(record: DatasetMetadata) -> dict:
    data = asdict(record)
    if record.spatial is None:
        # Keep the exact authenticated statistical manifest layout used by dev3.
        del data["spatial"]
    if record.retrieval.adapter == "local":
        data["retrieval"]["locator"] = None
    return json.loads(json.dumps(data, default=lambda obj: obj.isoformat()))


def _copy_object(source: BinaryIO, target: BinaryIO, expected: str) -> None:
    digest = hashlib.sha256()
    size = 0
    while chunk := source.read(65536):
        size += len(chunk)
        if size > _MAX_OBJECT:
            raise DataFormatError("Snapshot object exceeds 8 MiB")
        digest.update(chunk)
        target.write(chunk)
    if digest.hexdigest() != expected:
        raise ChecksumError(f"Snapshot object differs from expected SHA-256 {expected}")


def backup(
    path: Path | str,
    *,
    dataset_ids: Sequence[str] | None = None,
    source_dir: Path | str | None = None,
    registry: DatasetRegistry | None = None,
) -> Path:
    """Save all reviewed versions of selected IDs from a retained directory or cache."""
    registry = build_catalog() if registry is None else registry
    root = snapshot_dir() if source_dir is None else Path(source_dir)
    path = Path(path)
    if path.suffix.casefold() != ".zip":
        raise ValueError("Use a .zip filename for the backup")
    ids = [r.id for r in registry.list_datasets()] if dataset_ids is None else dataset_ids
    if isinstance(ids, str) or not ids or len(set(ids)) != len(ids):
        raise ValueError("Select one or more distinct dataset IDs")
    records = [
        registry.info(key, version)
        for key in sorted(ids)
        for version in sorted(registry.versions(key))
    ]
    digests = sorted({record.retrieval.sha256 for record in records})
    index = json.dumps(
        {"archive_format": 1, "releases": [_manifest(record) for record in records]},
        ensure_ascii=False,
        sort_keys=True,
    ).encode()
    if len(index) > _MAX_MANIFEST or len(digests) + 1 > _MAX_ENTRIES:
        raise DataFormatError("Too many releases for one snapshot archive")
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as out:
        temporary = Path(out.name)
    try:
        with ZipFile(temporary, "w", compression=ZIP_STORED, allowZip64=False) as archive:
            archive.writestr(_member(_INDEX), index)
            for digest in digests:
                local = root / digest
                if not has_object(local):
                    raise OfflineError(f"Missing retained snapshot {digest} at {root}")
                with (
                    open_object(local) as source,
                    archive.open(_member("objects/" + digest), "w") as dest,
                ):
                    _copy_object(source, dest, digest)
                if temporary.stat().st_size > _MAX_ARCHIVE:
                    raise DataFormatError("Archive exceeds 64 MiB")
        if temporary.stat().st_size > _MAX_ARCHIVE:
            raise DataFormatError("Archive exceeds 64 MiB")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)
    return path


def _check_directory(file: BinaryIO) -> None:
    # ZipFile loads the entire central directory. Bound it before constructing a reader.
    size = file.seek(0, os.SEEK_END)
    if size < _FOOTER.size or size > _MAX_ARCHIVE:
        raise DataFormatError("Invalid snapshot archive size")
    file.seek(-_FOOTER.size, os.SEEK_END)
    sig, disk, start, local, count, length, offset, comment = _FOOTER.unpack(file.read())
    if (
        sig != b"PK\x05\x06"
        or disk
        or start
        or comment
        or not 1 < count <= _MAX_ENTRIES
        or local != count
        or length > 128 * 1024
        or offset + length + _FOOTER.size != size
    ):
        raise DataFormatError("Unsupported or excessive ZIP directory")
    if size >= _FOOTER.size + 20:
        file.seek(-_FOOTER.size - 20, os.SEEK_END)
        if file.read(4) == b"PK\x06\x07":
            raise DataFormatError("ZIP64 is unsupported")


def _read_index(
    archive: ZipFile,
    registry: DatasetRegistry,
    expected_releases: frozenset[tuple[str, str]] | None,
) -> set[str]:
    infos = archive.infolist()
    names = set(archive.namelist())
    if len(infos) > _MAX_ENTRIES or len(infos) != len(names) or _INDEX not in names:
        raise DataFormatError("Missing manifest or duplicate archive entries")
    for info in infos:
        if (
            info.filename != info.orig_filename
            or info.flag_bits
            or info.extra
            or info.comment
            or info.compress_type != ZIP_STORED
            or info.compress_size != info.file_size
            or info.file_size > (_MAX_MANIFEST if info.filename == _INDEX else _MAX_OBJECT)
            or stat.S_IFMT(info.external_attr >> 16) not in (0, stat.S_IFREG)
            or info.external_attr & 0x410
        ):
            raise DataFormatError("Unsafe entry in snapshot archive")
    index = read_json(archive.read(_INDEX))
    if (
        not isinstance(index, dict)
        or set(index) != {"archive_format", "releases"}
        or type(index["archive_format"]) is not int
        or index["archive_format"] != 1
        or not isinstance(index["releases"], list)
        or not index["releases"]
    ):
        raise DataFormatError("Unsupported snapshot manifest")
    seen = set()
    digests = set()
    for entry in index["releases"]:
        if not isinstance(entry, dict) or not all(
            isinstance(entry.get(key), str) for key in ("id", "version")
        ):
            raise DataFormatError("Invalid release identity")
        key = (entry["id"], entry["version"])
        record = registry.info(*key)
        if key in seen or json.dumps(entry, sort_keys=True) != json.dumps(
            _manifest(record), sort_keys=True
        ):
            raise DataFormatError("Duplicate or unrecognized release manifest")
        seen.add(key)
        digests.add(record.retrieval.sha256)
    if expected_releases is not None and seen != expected_releases:
        raise DataFormatError("Archive release membership differs from the expected releases")
    if names != {_INDEX} | {"objects/" + digest for digest in digests}:
        raise DataFormatError("Archive entries differ from expected digest paths")
    return digests


def restore(
    path: Path | str,
    *,
    target_dir: Path | str | None = None,
    registry: DatasetRegistry | None = None,
    expected_releases: frozenset[tuple[str, str]] | None = None,
) -> tuple[Path, ...]:
    """Verify an entire archive against the installed registry before installing objects."""
    registry = build_catalog() if registry is None else registry
    root = snapshot_dir() if target_dir is None else Path(target_dir)
    root.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=root) as staging:
        stage = Path(staging)
        try:
            with open_object(Path(path)) as file:
                _check_directory(file)
                with ZipFile(file) as archive:
                    digests = sorted(_read_index(archive, registry, expected_releases))
                    for digest in digests:
                        with (
                            archive.open("objects/" + digest) as source,
                            (stage / digest).open("xb") as dest,
                        ):
                            _copy_object(source, dest, digest)
        except (BadZipFile, UnicodeError, RecursionError, NotImplementedError) as exc:
            raise DataFormatError("Malformed snapshot archive") from exc
        targets = tuple(root / digest for digest in digests)
        for target in targets:
            if target.is_symlink() or (target.exists() and not target.is_file()):
                raise DataFormatError(f"Unsafe existing object {target}")
            if has_object(target):
                verify_file(target, target.name, max_bytes=_MAX_OBJECT)
        for target in targets:
            if not has_object(target):
                try:
                    publish_new(stage / target.name, target)
                except FileExistsError:
                    verify_file(target, target.name, max_bytes=_MAX_OBJECT)
    return targets
