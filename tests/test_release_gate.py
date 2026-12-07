"""Publishing remains blocked until the released version and reviewed assets agree."""

from types import SimpleNamespace

import pytest

import ugdata as ug
from maintainer import release_gate


def test_publication_gate_requires_reviewed_wdi_recovery(monkeypatch):
    monkeypatch.setattr(ug, "__version__", "0.1.0")
    monkeypatch.setattr(release_gate, "REVIEWED_ASSETS", ())
    with pytest.raises(RuntimeError, match="reviewed public WDI asset pins"):
        release_gate.main()


def test_publication_gate_rejects_development_version(monkeypatch):
    keys = tuple((r.id, r.version) for r in ug.list_datasets() if r.retrieval.adapter == "wdi")
    monkeypatch.setattr(release_gate, "REVIEWED_ASSETS", (SimpleNamespace(releases=keys),))
    monkeypatch.setattr(ug, "__version__", "0.1.0.dev6")
    with pytest.raises(RuntimeError, match="version 0.1.0"):
        release_gate.main()


def test_publication_gate_excludes_private_sources(monkeypatch):
    keys = tuple((r.id, r.version) for r in ug.list_datasets() if r.retrieval.adapter == "wdi")
    private = ug.info("population.projections")
    asset = SimpleNamespace(releases=(*keys, (private.id, private.version)))
    monkeypatch.setattr(release_gate, "REVIEWED_ASSETS", (asset,))
    monkeypatch.setattr(ug, "__version__", "0.1.0")
    with pytest.raises(RuntimeError, match="reviewed public WDI asset pins"):
        release_gate.main()
