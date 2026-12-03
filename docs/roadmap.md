# Development roadmap

## Phase 0 — Foundation for review

Deliver the package, provenance model, registry, source protocol, local cache, synthetic tests and contributor documentation. Review the contracts and local verification report before starting ingestion.

## Phase 1 — One evidence-backed release

After Phase 0 approval, select one candidate release with the maintainer. Verify the original publisher, publication date, version, rights and schema from primary evidence. Document the permitted retrieval and storage model. Defer admission if any required evidence is missing.

Implement only the adapter and parsing behavior that the selected release requires. Test success, publisher changes, interrupted retrieval and invalid schema using synthetic fixtures. Review a reproducible retrieval and digest before admitting the first production record.

## Later milestones

Use experience with the first release to prioritize additional publishers, version selection and cache lifecycle controls. Before a public release, review distribution metadata, set up private vulnerability reporting and run the platform matrix. GitHub pushes and PyPI publication require explicit maintainer authorization.
