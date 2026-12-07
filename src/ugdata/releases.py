"""Public WDI archives authorized by the installed software release."""

import re
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

from .cache import materialize
from .errors import MetadataError, SourceError
from .https import HTTPSAdapter
from .metadata import DatasetMetadata, Retrieval
from .registry import DatasetRegistry
from .snapshots import restore

_WDI_FORMATS = {"wdi-population-v1", "wdi-series-v1"}
_ASSET_LIMIT = 64 * 1024 * 1024
_ASSET_URL = re.compile(
    r"https://api\.github\.com/repos/([A-Za-z0-9-]+)/([A-Za-z0-9_.-]+)/releases/assets/[1-9][0-9]*"
)


@dataclass(frozen=True)
class ReleaseAsset:
    """Trusted archive pin, independent of anything a server returns."""

    url: str
    sha256: str
    releases: tuple[tuple[str, str], ...]

    def __post_init__(self):
        match = _ASSET_URL.fullmatch(self.url)
        if not match or match[2] in {".", ".."}:
            raise MetadataError("Expected a numeric GitHub release asset API URL")
        if not re.fullmatch(r"[0-9a-f]{64}", self.sha256):
            raise MetadataError("A public archive needs a reviewed SHA-256 digest")
        if (
            not isinstance(self.releases, tuple)
            or not self.releases
            or any(
                not isinstance(key, tuple)
                or len(key) != 2
                or not all(isinstance(part, str) and part.strip() for part in key)
                for key in self.releases
            )
            or len(set(self.releases)) != len(self.releases)
        ):
            raise MetadataError("A public archive needs distinct reviewed release identities")


# Populate in a software release only after rights review and authorized publication.
# No network manifest, user URL or mutable latest-release lookup establishes trust.
REVIEWED_ASSETS: tuple[ReleaseAsset, ...] = ()


def public_asset(record: DatasetMetadata) -> ReleaseAsset | None:
    return next(
        (asset for asset in REVIEWED_ASSETS if (record.id, record.version) in asset.releases), None
    )


def install_asset(
    asset: ReleaseAsset, record: DatasetMetadata, registry: DatasetRegistry, root: Path
) -> Path:
    """Authenticate the entire archive and its catalog membership before restoring it."""
    restricted = DatasetRegistry()
    for key in asset.releases:
        member = registry.info(*key)
        if member.format not in _WDI_FORMATS or member.retrieval.adapter != "wdi":
            raise MetadataError("Only individually reviewed WDI releases can use a public asset")
        restricted.register_version(member)
    if (record.id, record.version) not in asset.releases:
        raise MetadataError("The selected release is absent from the public asset pin")
    locator = Retrieval("github-asset", asset.url, asset.sha256)
    adapter = HTTPSAdapter.github_release_asset(max_bytes=_ASSET_LIMIT)
    with TemporaryDirectory(prefix="ugdata-release-") as staging:
        try:
            path = materialize(
                locator, {locator.adapter: adapter}, Path(staging), max_bytes=_ASSET_LIMIT
            )
        except SourceError as exc:
            raise SourceError(
                f"Reviewed public snapshot unavailable for {record.id}: {exc}"
            ) from exc
        restore(
            path, target_dir=root, registry=restricted, expected_releases=frozenset(asset.releases)
        )
    return root / record.retrieval.sha256
