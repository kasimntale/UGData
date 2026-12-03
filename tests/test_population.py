"""Synthetic population observations. Values here carry no statistical meaning."""

import hashlib
import io
import json
from dataclasses import replace
from unittest.mock import Mock

import pandas as pd
import pytest

import ugdata as ug
from ugdata.errors import ChecksumError, DataFormatError, DatasetNotFoundError, OfflineError
from ugdata.worldbank import WorldBankAdapter, parse_population


def row(year="2001", value=17):
    return {
        "countryiso3code": "UGA",
        "country": {"id": "UG", "value": "Uganda"},
        "indicator": {"id": "SP.POP.TOTL"},
        "date": year,
        "value": value,
    }


def page(rows, number=1, total=None, size=100):
    total = len(rows) if total is None else total
    return [
        {
            "page": number,
            "pages": (total + size - 1) // size,
            "per_page": size,
            "total": total,
            "sourceid": "2",
            "lastupdated": "2000-01-01",
        },
        rows,
    ]


def encoded(value):
    return json.dumps(value).encode()


def test_public_offline_and_versions(tmp_path, synthetic):
    payload = encoded(page([row("2002", None), row("2001", 2**54 + 1)]))
    source = tmp_path / "synthetic.json"
    source.write_bytes(payload)
    record = replace(
        synthetic,
        format="wdi-population-v1",
        retrieval=ug.Retrieval("local", str(source), hashlib.sha256(payload).hexdigest()),
    )
    registry = ug.DatasetRegistry([record])
    options = {"registry": registry, "cache_dir": tmp_path / "cache"}
    with pytest.raises(OfflineError):
        ug.load(record.id, offline=True, **options)
    original = ug.download(record.id, **options)
    restored = ug.load(record.id, offline=True, **options)
    assert restored.year.tolist() == [2001, 2002]
    assert restored.population.tolist() == [2**54 + 1, pd.NA]
    assert restored.dtypes.astype(str).tolist() == ["string", "string", "int64", "Int64"]
    assert restored.attrs["source_metadata"]["sourceid"] == "2"
    revised = encoded(page([row()]))
    source.write_bytes(revised)
    newer = replace(
        record,
        version="synthetic-v2",
        retrieval=replace(record.retrieval, sha256=hashlib.sha256(revised).hexdigest()),
    )
    registry.register_version(newer, make_default=True)
    assert ug.download(record.id, **options) != original
    assert ug.load(record.id, **options).population.tolist() == [17]
    pd.testing.assert_frame_equal(
        ug.load(record.id, record.version, offline=True, **options), restored
    )
    with pytest.raises(DatasetNotFoundError):
        ug.download(record.id, "unknown", **options)
    original.write_bytes(b"damaged")
    with pytest.raises(ChecksumError):
        ug.load(record.id, record.version, offline=True, **options)


@pytest.mark.parametrize(
    "data",
    [
        {"message": "error"},
        page([row(), row()]),
        page([dict(row(), countryiso3code="XXX")]),
        page([dict(row(), indicator={"id": "wrong"})]),
        page([row("20xx")]),
        page([row(value=True)]),
        page([row(value=-1)]),
        page([row(value=1.5)]),
        page([row(value=2**63)]),
        page([{}]),
        page([row()], total=2),
        [None, []],
    ],
)
def test_malformed_population(tmp_path, synthetic, data):
    path = tmp_path / "synthetic"
    path.write_bytes(encoded(data))
    with pytest.raises(DataFormatError):
        parse_population(path, synthetic)


def test_paged_network_cache(tmp_path, synthetic):
    payloads = [encoded(page([row("2002")], 1, 2, 1)), encoded(page([row("2001")], 2, 2, 1))]
    packed = b"[" + b",".join(payloads) + b"]"
    url = "https://synthetic.invalid/?per_page=1"
    fetch = Mock(side_effect=[io.BytesIO(x) for x in payloads])
    transport = Mock(fetch=fetch, max_bytes=10000)
    record = replace(
        synthetic,
        format="wdi-population-v1",
        retrieval=ug.Retrieval("wdi", url, hashlib.sha256(packed).hexdigest()),
    )
    registry = ug.DatasetRegistry([record])
    options = {
        "registry": registry,
        "cache_dir": tmp_path / "cache",
        "adapters": {"wdi": WorldBankAdapter(transport)},
    }
    assert ug.download(record.id, **options).read_bytes() == packed
    assert ug.load(record.id, offline=True, **options).year.tolist() == [2001, 2002]
    assert [call.args[0] for call in fetch.call_args_list] == [url, url + "&page=2"]


def test_pagination_drift(synthetic):
    first = page([row()], 1, 2, 1)
    second = page([row()], 2, 2, 1)
    second[0]["lastupdated"] = "2001-01-01"
    transport = Mock(max_bytes=10000)
    transport.fetch.side_effect = [io.BytesIO(encoded(page)) for page in [first, second]]
    with pytest.raises(DataFormatError), WorldBankAdapter(transport).open(synthetic.retrieval):
        pass


def test_public_search():
    assert ug.search("population") == (ug.info("population.national"),)
    assert ug.info("population.national").publication_date is None
