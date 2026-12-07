"""Reviewed catalog and callable contracts cannot drift from generated references."""

from maintainer.documentation import verify


def test_generated_catalog_and_public_api_are_current():
    verify()
