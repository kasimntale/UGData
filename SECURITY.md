# Security policy

UGData is in pre-release development. Security fixes currently target the development branch.

## Reporting a concern

Lead maintainer Ntale Kasim intends to use GitHub Private Vulnerability Reporting
for kasimntale/UGData. Enable and verify that route after repository creation and
before publication. During local review, use the established private project
communication route. Include the version, platform, observed behavior and a minimal
synthetic example. Omit credentials, private datasets and personal information.

## Trust assumptions

Catalog records, registered adapters and the user's cache directory are trusted inputs. HTTPS requests validate certificates and target a configured publisher host. A SHA-256 mismatch stops loading. Investigate upstream revisions separately and register a new snapshot with its own digest after review. Preserve the original manifest.
