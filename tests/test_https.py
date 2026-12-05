"""Synthetic HTTP exchanges; no test in this module uses a network socket."""

import io
import ssl
from unittest.mock import Mock
from urllib.error import HTTPError, URLError

import pytest

from ugdata import HTTPSAdapter
from ugdata.errors import SourceError

URL = "https://synthetic.invalid/fixture"


class Response(io.BytesIO):
    status = 200

    def __init__(self, data: bytes, headers=None):
        super().__init__(data)
        self.headers = headers or {}


def transport(monkeypatch, *events):
    adapter = HTTPSAdapter(("synthetic.invalid",), timeout=7, max_bytes=10)
    request = Mock(side_effect=events)
    monkeypatch.setattr(adapter._opener, "open", request)
    sleep = Mock()
    monkeypatch.setattr("ugdata.https.time.sleep", sleep)
    return adapter, request, sleep


def test_retry_timeout_then_rate_limit(monkeypatch):
    limited = HTTPError(URL, 429, "", {"Retry-After": "3"}, None)
    adapter, request, sleep = transport(
        monkeypatch, TimeoutError(), limited, Response(b"synthetic")
    )
    with adapter.fetch(URL) as body:
        assert body.read() == b"synthetic"
    assert [call.args[0] for call in sleep.call_args_list] == [0.5, 3]
    assert request.call_args.kwargs["timeout"] == 7


@pytest.mark.parametrize(
    "event",
    [
        Response(b"01234567890"),
        Response(b"", {"Content-Length": "11"}),
        HTTPError(URL, 403, "", {}, None),
        HTTPError(URL, 429, "", {"Retry-After": "90"}, None),
        URLError(ssl.SSLCertVerificationError("synthetic invalid certificate")),
    ],
)
def test_permanent_errors(monkeypatch, event):
    adapter, request, sleep = transport(monkeypatch, event)
    with pytest.raises(SourceError), adapter.fetch(URL):
        pass
    request.assert_called_once()
    sleep.assert_not_called()


def test_exhausted_retries(monkeypatch):
    adapter, request, sleep = transport(monkeypatch, *[TimeoutError()] * 3)
    with pytest.raises(SourceError), adapter.fetch(URL):
        pass
    assert request.call_count == 3 and sleep.call_count == 2


def test_retry_truncated_body(monkeypatch):
    adapter, _, _ = transport(monkeypatch, Response(b"a", {"Content-Length": "2"}), Response(b"ok"))
    with adapter.fetch(URL) as body:
        assert body.read() == b"ok"


@pytest.mark.parametrize(
    "url",
    [
        "http://synthetic.invalid/",
        "https://other.invalid/",
        URL + "/%2e%2e/x",
        "https://user@synthetic.invalid/x",
        URL + "/%252e%252e/",
        URL + "\n",
    ],
)
def test_unsafe_locators(monkeypatch, url):
    adapter, request, _ = transport(monkeypatch)
    with pytest.raises(SourceError), adapter.fetch(url):
        pass
    request.assert_not_called()


def test_redirect_handler_rejects_external_target():
    from urllib.request import Request

    adapter = HTTPSAdapter(("synthetic.invalid",))
    with pytest.raises(SourceError, match="redirect"):
        adapter._opener.error(
            "http",
            Request(URL),
            Response(b""),
            302,
            "Found",
            {"location": "https://another.invalid/elsewhere"},
        )
