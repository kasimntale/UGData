"""Public exceptions raised by UGData."""


class UGDataError(Exception):
    """Base class for library errors."""


class MetadataError(UGDataError, ValueError):
    """A dataset record is incomplete or inconsistent."""


class DuplicateDatasetError(UGDataError):
    """A registry already contains this identifier."""


class DatasetNotFoundError(UGDataError, LookupError):
    """The requested identifier is absent from the registry."""


class SourceError(UGDataError):
    """The requested adapter is unavailable or retrieval failed."""


class CacheError(UGDataError):
    """A cache filesystem operation failed."""


class ChecksumError(CacheError):
    """Retrieved or cached bytes differ from the registered SHA-256 digest."""


class OfflineError(SourceError):
    """Requested artifact is absent from the local cache in offline mode."""


class DataFormatError(UGDataError, ValueError):
    """The source artifact violates the registered dataset format."""
