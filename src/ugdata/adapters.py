"""Source adapter contract and the built-in local file reader."""

from contextlib import AbstractContextManager
from pathlib import Path
from typing import BinaryIO, Protocol

from .errors import SourceError
from .metadata import Retrieval


class SourceAdapter(Protocol):
    """Supply a readable binary stream and close it when the context exits."""

    def open(self, retrieval: Retrieval) -> AbstractContextManager[BinaryIO]:
        """Open the artifact identified by the retrieval metadata."""
        ...


class LocalFileAdapter:
    """Read an explicitly selected local artifact by absolute path."""

    def open(self, retrieval: Retrieval) -> BinaryIO:
        """Open the local file for binary reading."""
        path = Path(retrieval.locator)
        if not path.is_absolute():
            raise SourceError("Local retrieval requires an absolute path")
        return path.open("rb")
