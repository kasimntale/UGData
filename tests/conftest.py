"""Synthetic records and bytes for offline tests. No real publisher or dataset."""

import hashlib
import socket
from datetime import date
from pathlib import Path

import pytest

from ugdata import DatasetMetadata, Field, Retrieval


@pytest.fixture(autouse=True)
def isolated_storage(tmp_path, monkeypatch):
    """The standard suite must pass without access to a maintainer archive."""
    monkeypatch.setenv("UGDATA_SNAPSHOT_DIR", str(tmp_path / "empty-snapshots"))
    monkeypatch.setenv("UGDATA_CACHE_DIR", str(tmp_path / "isolated-cache"))

    def offline_only(*args, **kwargs):
        raise AssertionError("Network access in the offline suite")

    monkeypatch.setattr(socket, "create_connection", offline_only)


@pytest.fixture
def synthetic(tmp_path: Path) -> DatasetMetadata:
    """Create a clearly marked synthetic release in a per-test directory."""
    source = tmp_path / "synthetic.csv"
    payload = b"synthetic_label\nsynthetic-value\n"
    source.write_bytes(payload)
    return DatasetMetadata(
        id="synthetic-example",
        title="Synthetic fixture",
        description="Imaginary test rows",
        publisher="Synthetic test publisher",
        source_url="https://synthetic.invalid/record",
        publication_date=date(2000, 1, 1),
        version="synthetic-v1",
        license="Synthetic test statement only",
        schema=(Field("synthetic_label", "text"),),
        retrieval=Retrieval("local", str(source), hashlib.sha256(payload).hexdigest()),
    )
