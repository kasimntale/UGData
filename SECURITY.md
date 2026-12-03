# Security policy

UGData is in pre-release development. Security fixes currently target the development branch.

## Reporting a concern

Use the project's private vulnerability reporting channel when the public repository enables it. During local development, contact the maintainer through the private channel used to share the checkout. Include the affected version, platform, observed behavior and a minimal synthetic example. Omit credentials, private datasets and personal information. A public reporting address has yet to be designated.

## Trust assumptions

Catalog records, registered adapters and the user's cache directory are trusted inputs. A checksum detects differences from the reviewed artifact. Publisher identity and permission to access data require separate review. Investigate any mismatch against the publisher's release before updating a registered digest.
