# Offline functionality

Offline mode loads a selected reviewed digest from verified working cache or private retention. A missing object raises OfflineError before network access.

```python
import ugdata as ug

r = ug.info("population.national")
ug.download(r.id, version=r.version)
frame = ug.load(r.id, version=r.version, offline=True)
print(r.retrieval.sha256, len(frame))
```

The initial download needs exact pinned publisher bytes or a verified backup. The public WDI client is implemented and locally simulated. A published trusted asset still requires authorization. Use UGDATA_CACHE_DIR and UGDATA_SNAPSHOT_DIR or explicit paths. Keep a compatible trusted wheel with historical archives. Restore snapshots before executing tutorials and notebooks. [Backup and restore](snapshots.md) · [Cache recovery](cache.md)
