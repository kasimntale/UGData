# Security policy

UGData is in pre-release development. Security fixes currently target the development branch.

## Reporting a concern

Report concerns through [GitHub Private Vulnerability Reporting](https://github.com/kasimntale/UGData/security/advisories/new).
The route is enabled for kasimntale/UGData and maintained by Ntale Kasim.
Do not disclose vulnerabilities in public issues. Include the version, platform, observed behavior and a minimal
synthetic example. Omit credentials, private datasets and personal information.

## Trust assumptions

Catalog records, registered adapters and the user's cache directory are trusted inputs. HTTPS requests validate certificates and target a configured publisher host. A SHA-256 mismatch stops loading. Investigate upstream revisions separately and register a new snapshot with its own digest after review. Preserve the original manifest.
