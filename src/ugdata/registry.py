"""In-memory catalog of dataset releases."""

from collections.abc import Iterable

from .errors import DatasetNotFoundError, DuplicateDatasetError
from .metadata import DatasetMetadata


class DatasetRegistry:
    """Index one active release per identifier. Results are ordered by identifier."""

    def __init__(self, datasets: Iterable[DatasetMetadata] = ()) -> None:
        self._records: dict[str, DatasetMetadata] = {}
        self._versions: dict[tuple[str, str], DatasetMetadata] = {}
        for dataset in datasets:
            self.register(dataset)

    def register(self, dataset: DatasetMetadata) -> None:
        """Add a record, rejecting duplicate identifiers."""
        if dataset.id in self._records:
            raise DuplicateDatasetError(dataset.id)
        self._records[dataset.id] = dataset
        self._versions[dataset.id, dataset.version] = dataset

    def register_version(self, dataset: DatasetMetadata, *, make_default: bool = False) -> None:
        """Retain an additional version, optionally selecting it for unversioned lookups."""
        if dataset.id not in self._records:
            self.register(dataset)
            return
        key = (dataset.id, dataset.version)
        if key in self._versions:
            raise DuplicateDatasetError(key)
        self._versions[key] = dataset
        if make_default:
            self._records[dataset.id] = dataset

    def versions(self, dataset_id: str) -> tuple[str, ...]:
        """List available versions for the given identifier."""
        self.info(dataset_id)
        return tuple(version for key, version in self._versions if key == dataset_id)

    def list_datasets(
        self, *, category: str | None = None, publisher: str | None = None
    ) -> tuple[DatasetMetadata, ...]:
        """Return an immutable snapshot of the catalog."""
        return tuple(
            r
            for _, r in sorted(self._records.items())
            if (category is None or r.category.casefold() == category.casefold())
            and (publisher is None or r.publisher.casefold() == publisher.casefold())
        )

    def search(self, query: str) -> tuple[DatasetMetadata, ...]:
        """Match a case-insensitive substring in ID, title, description or publisher."""
        needle = query.strip().casefold()
        return tuple(
            record
            for record in self.list_datasets()
            if any(
                needle in text.casefold()
                for text in (
                    record.id,
                    record.title,
                    record.description,
                    record.publisher,
                    record.indicator,
                    record.unit,
                    record.geographic_level,
                    *record.tags,
                )
            )
        )

    def info(self, dataset_id: str, version: str | None = None) -> DatasetMetadata:
        """Return the record for an exact, case-sensitive identifier."""
        try:
            if version is not None:
                return self._versions[dataset_id, version]
            return self._records[dataset_id]
        except KeyError:
            raise DatasetNotFoundError(
                dataset_id if version is None else (dataset_id, version)
            ) from None
