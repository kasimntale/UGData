"""Portable publication, retained provenance and safe spreadsheet defaults."""

import csv
import errno
import hashlib
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import numpy as np
import pandas as pd
import pytest

import ugdata as ug
from ugdata import exports, publication


@pytest.fixture
def table():
    frame = pd.DataFrame({"crs": ['North, "East"\rzone\nline'], "value": [-2.5]})
    frame.attrs.update(
        dataset=ug.info("population.national"),
        filters={"start_year": np.int64(2010)},
        formula="Synthetic subtotal",
        area_count=2,
    )
    return frame


@pytest.mark.parametrize("value", ["=sample", " +sample", "-sample", "@sample", "＝sample", "\tq"])
def test_csv_formula_policy_preserves_source(table, tmp_path, value):
    path = tmp_path / "table.csv"
    table.loc[0, "crs"] = value
    with pytest.raises(ValueError, match="formula-like"):
        ug.export(table, path)
    assert not list(tmp_path.iterdir())
    output, sidecar = ug.export(table, path, csv_formula_policy="preserve")
    with output.open(encoding="utf-8", newline="") as source:
        assert list(csv.reader(source)) == [["crs", "value"], [value, "-2.5"]]
    assert json.loads(sidecar.read_bytes())["csv_formula_policy"] == "preserve"
    assert table.loc[0, "crs"] == value


def test_csv_headers_checked(table, tmp_path):
    with pytest.raises(ValueError, match="formula-like"):
        ug.export(table.rename(columns={"crs": "=example"}), tmp_path / "bad.csv")
    with pytest.raises(ValueError, match="csv_formula_policy"):
        ug.export(table, tmp_path / "bad.csv", csv_formula_policy=None)


def test_export_csv_commas_crlf_negative_values_and_aggregation(table, tmp_path):
    output, sidecar = ug.export(table, tmp_path / "table.csv")
    with output.open(encoding="utf-8", newline="") as source:
        assert list(csv.reader(source))[1] == [table.crs[0], "-2.5"]
    notice = json.loads(sidecar.read_bytes())
    assert notice["filters"] == {"start_year": 2010}
    assert notice["area_count"] == 2 and notice["formula"] == table.attrs["formula"]
    assert notice["sources"][0]["attribution"] == table.attrs["dataset"].snapshot.attribution


def test_failed_data_publication_reports_complete_sidecar(table, tmp_path, monkeypatch):
    path = tmp_path / "table.csv"
    publish = publication.publish_new

    def collide(staged, dest):
        if dest == path:
            dest.write_bytes(b"independent writer")
        return publish(staged, dest)

    monkeypatch.setattr(exports, "publish_new", collide)
    with pytest.raises(exports.PartialExportError) as error:
        ug.export(table, path)
    assert isinstance(error.value.__cause__, FileExistsError)
    assert path.read_bytes() == b"independent writer" and error.value.failed == path
    assert json.loads(error.value.published.read_bytes())["rows"] == 1


def test_competing_exports_complete_pair(table, tmp_path):
    barrier = Barrier(4)
    path = tmp_path / "shared.csv"

    def writer(i):
        frame = table.assign(value=i)
        frame.attrs.update(formula=f"writer {i}")
        barrier.wait()
        try:
            return ug.export(frame, path)
        except FileExistsError:
            return None

    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(writer, range(4)))
    assert sum(item is not None for item in results) == 1
    output, sidecar = next(item for item in results if item)
    notice = json.loads(sidecar.read_bytes())
    assert notice["sha256"] == hashlib.sha256(output.read_bytes()).hexdigest()
    assert notice["formula"] == f"writer {pd.read_csv(output).loc[0, 'value']}"


@pytest.mark.skipif(sys.platform not in ("linux", "darwin"), reason="POSIX exclusive rename")
def test_unavailable_hardlinks_use_native_no_replace(tmp_path, monkeypatch):
    def unsupported(*args):
        raise OSError(errno.ENOTSUP, "Link unsupported")

    monkeypatch.setattr(os, "link", unsupported)
    src, dst = tmp_path / "staged", tmp_path / "complete"
    src.write_bytes(b"first")
    publication.publish_new(src, dst)
    src.write_bytes(b"second")
    with pytest.raises(FileExistsError):
        publication.publish_new(src, dst)
    assert dst.read_bytes() == b"first" and src.read_bytes() == b"second"


def test_refuse_when_exclusive_publication_unavailable(table, tmp_path, monkeypatch):
    def unsupported(*args):
        raise OSError(errno.ENOTSUP, "Exclusive publish unsupported")

    monkeypatch.setattr(exports, "publish_new", unsupported)
    with pytest.raises(OSError, match="unsupported"):
        ug.export(table, tmp_path / "data.csv")
    assert not list(tmp_path.iterdir())


def test_gpkg_preserves_conflicting_driver_fields(tmp_path):
    gpd = pytest.importorskip("geopandas")
    from shapely.geometry import box

    frame = gpd.GeoDataFrame(
        {"fid": ["synthetic-id"], "geom": ["text"]}, geometry=[box(0, 0, 1, 1)], crs=4326
    )
    frame.attrs["dataset"] = ug.info("geography.national")
    path, _ = ug.export(frame, tmp_path / "data.gpkg")
    saved = gpd.read_file(path, engine="pyogrio")
    assert saved["fid"].tolist() == ["synthetic-id"] and saved["geom"].tolist() == ["text"]
    assert saved.geometry.equals(frame.geometry)
