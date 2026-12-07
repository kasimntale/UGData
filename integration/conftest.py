"""Live publisher checks explicitly bypass the optional reviewed release-asset route."""

import pytest

from ugdata.https import HTTPSAdapter
from ugdata.worldbank import WorldBankAdapter


@pytest.fixture
def publisher_adapters():
    return {"wdi": WorldBankAdapter(HTTPSAdapter(("api.worldbank.org",)))}
