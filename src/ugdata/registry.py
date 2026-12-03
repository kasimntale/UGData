"""In-memory catalog of dataset releases."""

from collections.abc import Iterable

from .errors import DatasetNotFoundError, DuplicateDatasetError
from .metadata import DatasetMetadata


class DatasetRegistry:
    """Index one active release per identifier. Results are ordered by identifier."""

    def __init__(self, datasets: Iterable[DatasetMetadata] = ()) -> None:
        self._records: dict[str, DatasetMetadata] = {}
        for dataset in datasets:
            self.register(dataset)

    def register(self, dataset: DatasetMetadata) -> None:
        """Add a record, rejecting duplicate identifiers."""
        if dataset.id in self._records:
            raise DuplicateDatasetError(dataset.id)
        self._records[dataset.id] = dataset

    def list_datasets(self) -> tuple[DatasetMetadata, ...]:
        """Return an immutable snapshot of the catalog."""
        return tuple(self._records[key] for key in sorted(self._records))

    def search(self, query: str) -> tuple[DatasetMetadata, ...]:
        """Match a case-insensitive substring in ID, title, description or publisher."""
        needle = query.strip().casefold()
        return tuple(
            record
            for record in self.list_datasets()
            if any(
                needle in text.casefold()
                for text in (record.id, record.title, record.description, record.publisher)
            )
        )

    def info(self, dataset_id: str) -> DatasetMetadata:
        """Return the record for an exact, case-sensitive identifier."""
        try:
            return self._records[dataset_id]
        except KeyError:
            raise DatasetNotFoundError(dataset_id) from None
