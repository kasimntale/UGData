"""Catalog and provenance contracts, exercised with synthetic records."""

from dataclasses import replace

import pytest

from ugdata import DatasetMetadata, DatasetRegistry, Field, info, list_datasets, load, search
from ugdata.errors import DatasetNotFoundError, DuplicateDatasetError, MetadataError


def test_production_catalog_excludes_fixtures(synthetic: DatasetMetadata) -> None:
    DatasetRegistry([synthetic])
    assert list_datasets() == search("")
    assert info("population.national") in list_datasets()
    assert synthetic.id not in {record.id for record in list_datasets()}
    for lookup in (info, load):
        with pytest.raises(DatasetNotFoundError):
            lookup(synthetic.id)


def test_discovery(synthetic: DatasetMetadata) -> None:
    other = replace(synthetic, id="another-test", publisher="Another test publisher")
    registry = DatasetRegistry([synthetic, other])
    assert list_datasets(registry=registry) == (other, synthetic)
    assert search("  SYNTHETIC TEST PUblisher ", registry=registry) == (synthetic,)
    assert search("imaginary", registry=registry) == (other, synthetic)
    assert search(" ", registry=registry) == (other, synthetic)
    assert search("absent", registry=registry) == ()
    assert info(other.id, registry=registry) is other
    with pytest.raises(DuplicateDatasetError):
        registry.register(replace(other, version="newer"))


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("id", "../bad"),
        ("source_url", "relative"),
        ("source_url", "http://["),
        ("publication_date", "yesterday"),
        ("publisher", " "),
        ("license", ""),
        ("title", ""),
        ("description", ""),
        ("version", ""),
        ("retrieval", None),
        ("schema", ()),
        ("schema", ("untyped",)),
        ("schema", (Field("x", "text"),) * 2),
    ],
)
def test_invalid_metadata(synthetic: DatasetMetadata, field: str, value: object) -> None:
    with pytest.raises(MetadataError):
        replace(synthetic, **{field: value})


@pytest.mark.parametrize(("field", "value"), [("sha256", "xyz"), ("adapter", ""), ("locator", "")])
def test_invalid_retrieval(synthetic: DatasetMetadata, field: str, value: str) -> None:
    with pytest.raises(MetadataError):
        replace(synthetic.retrieval, **{field: value})
