# Frequently asked questions

## Does the package contain all data?

It contains reviewed metadata. The 26 WDI releases can be recovered from the pinned,
attributed public archive. UBOS and geographic raw bytes come from their publishers
or verified private recovery material; they are not included in that archive.

## Is UGData an official government product?

It is independent research software. Source names identify publishers.

## Why are some values missing?

The sources report nulls. UGData preserves them and does no automatic imputation.

## Does check_updates discover every upstream revision?

It reads installed trusted catalog choices and local cache availability offline. Upstream acquisition and review are separate maintainer operations.

## Can I sum every projections row?

Total, Male and Female overlap, as do geographic levels. Choose one level and category with aggregate_projections.

## Can I create a current district population map?

The admitted layers are historical national and regional polygons with no approved statistical crosswalk. The separate synthetic example demonstrates the API using generated data.

## Can I distribute an exported table?

Review provider-specific rights and your intended use. [Licensing](licensing.md)
