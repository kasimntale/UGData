"""Reviewed catalog and callable contracts cannot drift from generated references."""

from pathlib import Path

import pandas as pd
import pytest

import ugdata as ug
from maintainer.documentation import signature, verify


def test_generated_catalog_and_public_api_are_current():
    verify()


@pytest.mark.parametrize("module", ["pandas.core.frame", "pandas"])
def test_dataframe_annotation_uses_public_namespace(monkeypatch, module):
    """The same public return type must render identically across pandas releases."""
    monkeypatch.setattr(pd.DataFrame, "__module__", module)
    assert signature(ug.load).endswith("-> pandas.DataFrame")


@pytest.mark.parametrize("module", ["pathlib._local", "pathlib"])
def test_path_annotations_use_public_namespace(monkeypatch, module):
    """Path's Python 3.13 implementation move does not change its public contract."""
    monkeypatch.setattr(Path, "__module__", module)
    rendered = signature(ug.download)
    assert rendered.endswith("-> pathlib.Path")
    assert "pathlib._local" not in rendered
