# Security policy

UGData is in pre-release development. Security fixes currently target the development branch.

## Reporting a concern

Use the project's private vulnerability reporting channel when the public repository enables it. During local development, contact the maintainer through the private channel used to share the checkout. Include the affected version, platform, observed behavior and a minimal synthetic example. Omit credentials, private datasets and personal information. A public reporting address has yet to be designated.

## Trust assumptions

Catalog records, registered adapters and the user's cache directory are trusted inputs. HTTPS requests validate certificates and target a configured publisher host. A SHA-256 mismatch stops loading. Investigate upstream revisions separately and register a new snapshot with its own digest after review. Preserve the original manifest.
