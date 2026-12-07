"""Bounded HTTPS GETs for explicitly trusted publisher hosts."""

import http.client
import math
import re
import ssl
import time
from collections.abc import Iterator
from contextlib import AbstractContextManager, contextmanager
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from tempfile import SpooledTemporaryFile
from typing import BinaryIO
from urllib.error import HTTPError, URLError
from urllib.parse import SplitResult, unquote, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from .errors import SourceError
from .metadata import Retrieval

DEFAULT_MAX_BYTES = 8 * 1024 * 1024


def _safe_url(url: str, hosts: frozenset[str]) -> SplitResult:
    if not isinstance(url, str) or any(ord(c) < 33 or ord(c) == 127 for c in url):
        raise SourceError("HTTPS URL contains whitespace or control characters")
    try:
        parts = urlsplit(url)
        port = parts.port
    except ValueError as exc:
        raise SourceError("Malformed HTTPS URL") from exc
    path = unquote(parts.path)
    if (
        parts.scheme != "https"
        or parts.hostname not in hosts
        or parts.username is not None
        or parts.password is not None
        or port not in (None, 443)
        or parts.fragment
        or "\\" in path
        or "%" in path
        or ".." in path.split("/")
        or any(ord(c) < 32 or ord(c) == 127 for c in path)
    ):
        raise SourceError("URL must identify a safe path on an approved HTTPS host")
    return parts


class _RejectRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        fp.close()
        raise SourceError(f"Publisher returned an unsupported redirect (HTTP {code})")


class _GitHubAssetRedirect(_RejectRedirect):
    def http_error_302(self, req, fp, code, msg, headers):
        # The normal urllib redirect handler reads the intermediate body without a
        # byte limit. A signed asset Location suffices. Never copy request secrets.
        fp.close()
        if urlsplit(req.full_url).hostname != "api.github.com" or req.get_method() != "GET":
            raise SourceError("Repeated or unsupported release asset redirect")
        target = headers.get("Location")
        _safe_url(target, frozenset({"release-assets.githubusercontent.com"}))
        redirected = Request(
            target, headers={"Accept-Encoding": "identity", "User-Agent": "UGData"}
        )
        return self.parent.open(redirected, timeout=req.timeout)


class HTTPSAdapter:
    """Allow-listed HTTPS retrieval with bounded replay of interrupted GET requests."""

    def __init__(
        self,
        hosts: tuple[str, ...],
        *,
        timeout: float = 20,
        max_bytes: int = DEFAULT_MAX_BYTES,
        attempts: int = 3,
    ) -> None:
        if (
            type(timeout) not in (int, float)
            or not math.isfinite(timeout)
            or timeout <= 0
            or type(max_bytes) is not int
            or max_bytes <= 0
            or type(attempts) is not int
            or not 1 <= attempts <= 5
        ):
            raise ValueError("Invalid transport bounds")
        self.hosts = frozenset(hosts)
        self.timeout = timeout
        self.max_bytes = max_bytes
        self.attempts = attempts
        self._asset_api = False
        self._opener = build_opener(_RejectRedirect())

    @classmethod
    def github_release_asset(cls, *, max_bytes: int) -> "HTTPSAdapter":
        """Fetch a numeric public GitHub release asset with one narrowly bounded CDN hop."""
        adapter = cls(("api.github.com",), max_bytes=max_bytes)
        adapter._asset_api = True
        adapter._opener = build_opener(_GitHubAssetRedirect())
        return adapter

    def open(self, retrieval: Retrieval) -> AbstractContextManager[BinaryIO]:
        """Open a verified-TLS response body for the requested locator."""
        return self.fetch(retrieval.locator)

    @contextmanager
    def fetch(self, url: str) -> Iterator[BinaryIO]:
        """Download in chunks. Retry transport failures before exposing any bytes."""
        parts = _safe_url(url, self.hosts)
        headers = {"Accept-Encoding": "identity", "User-Agent": "UGData"}
        if self._asset_api:
            if parts.query or not re.fullmatch(
                r"/repos/[A-Za-z0-9-]+/[A-Za-z0-9_.-]+/releases/assets/[1-9][0-9]*", parts.path
            ):
                raise SourceError("Expected a numeric GitHub release asset API URL")
            headers["Accept"] = "application/octet-stream"
        request = Request(url, headers=headers)
        with SpooledTemporaryFile(max_size=256 * 1024, mode="w+b") as body:
            for attempt in range(self.attempts):
                delay = 0.5 * 2**attempt
                try:
                    with self._opener.open(request, timeout=self.timeout) as response:
                        if response.status != 200:
                            raise SourceError(f"Expected HTTP 200, got {response.status}")
                        length = response.headers.get("Content-Length")
                        if length is not None and (
                            not length.isascii()
                            or not length.isdigit()
                            or len(length) > 18
                            or int(length) > self.max_bytes
                        ):
                            raise SourceError("Invalid or excessive response size")
                        while chunk := response.read(65536):
                            if body.tell() + len(chunk) > self.max_bytes:
                                raise SourceError("Download exceeds size limit")
                            body.write(chunk)
                        if length is not None and body.tell() != int(length):
                            raise http.client.IncompleteRead(b"")
                    break
                except HTTPError as exc:
                    exc.close()
                    if exc.code not in (408, 429, 500, 502, 503, 504):
                        raise SourceError(f"Publisher returned HTTP {exc.code}") from exc
                    hint = exc.headers.get("Retry-After")
                    if hint:
                        try:
                            if hint.isascii() and hint.isdigit():
                                wait = int(hint)
                            else:
                                wait = (
                                    parsedate_to_datetime(hint) - datetime.now(timezone.utc)
                                ).total_seconds()
                            delay = max(delay, wait)
                        except (TypeError, ValueError, OverflowError):
                            pass
                    reason = f"HTTP {exc.code}"
                except (URLError, TimeoutError, ConnectionError, http.client.HTTPException) as exc:
                    if isinstance(getattr(exc, "reason", exc), ssl.SSLError):
                        raise SourceError("HTTPS certificate or TLS validation failed") from exc
                    reason = str(exc)
                if delay > 30 or attempt + 1 == self.attempts:
                    raise SourceError(f"HTTPS retrieval stopped: {reason}")
                time.sleep(delay)
                body.seek(0)
                body.truncate()
            body.seek(0)
            yield body
