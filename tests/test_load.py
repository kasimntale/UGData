"""Offline integration and failure tests for synthetic artifacts."""

import io
import os
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import replace
from pathlib import Path
from typing import BinaryIO

import pytest

from ugdata import DatasetMetadata, DatasetRegistry, Retrieval, download
from ugdata.errors import CacheError, ChecksumError, SourceError


@pytest.mark.skipif(os.name != "nt", reason="Windows file sharing semantics")
def test_transient_sharing_denial(synthetic, monkeypatch):
    from ugdata.cache import verify_file

    record = synthetic.retrieval
    original = Path.open
    attempts = []

    def shared_open(path, *args, **kwargs):
        attempts.append(path)
        if len(attempts) == 1:
            raise PermissionError("synthetic transient sharing denial")
        return original(path, *args, **kwargs)

    monkeypatch.setattr(Path, "open", shared_open)
    verify_file(Path(record.locator), record.sha256)
    assert len(attempts) == 2


def test_concurrent_loads(synthetic: DatasetMetadata, tmp_path: Path) -> None:
    registry = DatasetRegistry([synthetic])
    cache = tmp_path / "cache"
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [
            executor.submit(download, synthetic.id, registry=registry, cache_dir=cache)
            for _ in range(12)
        ]
        paths = {future.result() for future in futures}
    assert paths == set(cache.iterdir()) == {cache / synthetic.retrieval.sha256}
    assert paths.pop().read_bytes() == Path(synthetic.retrieval.locator).read_bytes()


def test_verified_offline_cache(
    synthetic: DatasetMetadata, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = tmp_path / "cache"
    monkeypatch.setenv("UGDATA_CACHE_DIR", str(root))
    registry = DatasetRegistry([synthetic])
    source = Path(synthetic.retrieval.locator)
    payload = source.read_bytes()
    path = download(synthetic.id, registry=registry)
    assert path == root / synthetic.retrieval.sha256
    assert path.read_bytes() == payload
    source.unlink()
    assert download(synthetic.id, registry=registry) == path
    path.write_bytes(b"corrupt synthetic bytes")
    with pytest.raises(ChecksumError):
        download(synthetic.id, registry=registry)


def test_failed_fetch_and_retry(synthetic: DatasetMetadata, tmp_path: Path) -> None:
    root = tmp_path / "cache"
    registry = DatasetRegistry([synthetic])
    source = Path(synthetic.retrieval.locator)
    original = source.read_bytes()
    source.write_bytes(b"changed synthetic release")
    with pytest.raises(ChecksumError):
        download(synthetic.id, registry=registry, cache_dir=root)
    assert list(root.iterdir()) == []
    source.unlink()
    with pytest.raises(SourceError) as failure:
        download(synthetic.id, registry=registry, cache_dir=root)
    assert isinstance(failure.value.__cause__, FileNotFoundError)
    assert list(root.iterdir()) == []
    source.write_bytes(original)
    assert download(synthetic.id, registry=registry, cache_dir=root).read_bytes() == original


def test_cache_io_failure(synthetic: DatasetMetadata) -> None:
    with pytest.raises(CacheError) as failure:
        download(
            synthetic.id,
            registry=DatasetRegistry([synthetic]),
            cache_dir=synthetic.retrieval.locator,
        )
    assert isinstance(failure.value.__cause__, OSError)


def test_adapter_extension(synthetic: DatasetMetadata, tmp_path: Path) -> None:
    payload = Path(synthetic.retrieval.locator).read_bytes()
    retrieval = replace(synthetic.retrieval, adapter="synthetic-memory", locator="test-key")
    registry = DatasetRegistry([replace(synthetic, retrieval=retrieval)])
    cache = tmp_path / "cache"

    class MemoryAdapter:
        @contextmanager
        def open(self, metadata: Retrieval) -> Iterator[BinaryIO]:
            assert metadata == retrieval
            with io.BytesIO(payload) as stream:
                yield stream

    with pytest.raises(SourceError, match="No adapter"):
        download(synthetic.id, registry=registry, cache_dir=cache)
    path = download(
        synthetic.id,
        registry=registry,
        adapters={retrieval.adapter: MemoryAdapter()},
        cache_dir=cache,
    )
    assert path.read_bytes() == payload


def test_partial_stream_failure(synthetic: DatasetMetadata, tmp_path: Path) -> None:
    class BrokenStream(io.BytesIO):
        def read(self, size: int = -1) -> bytes:
            if self.tell():
                raise OSError("synthetic interrupted read")
            return super().read(size)

    class BrokenAdapter:
        def open(self, metadata: Retrieval) -> BinaryIO:
            return BrokenStream(b"partial synthetic content")

    root = tmp_path / "cache"
    with pytest.raises(SourceError):
        download(
            synthetic.id,
            registry=DatasetRegistry([synthetic]),
            adapters={"local": BrokenAdapter()},
            cache_dir=root,
        )
    assert list(root.iterdir()) == []
