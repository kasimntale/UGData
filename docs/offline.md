# Offline functionality

Offline mode loads a selected reviewed digest from verified working cache or private retention. A missing object raises OfflineError before network access.

```python
import ugdata as ug

r = ug.info("population.national")
ug.download(r.id, version=r.version)
frame = ug.load(r.id, version=r.version, offline=True)
print(r.retrieval.sha256, len(frame))
```

The first WDI download uses the reviewed
[public snapshot release](https://github.com/kasimntale/UGData/releases/tag/data-wdi-2026-12-07).
The installed catalog pins numeric asset 845550762, the archive digest and exactly
26 dataset versions. The first fetch restores all 26 verified objects; later loads
can run offline. No GitHub account or token is needed. UBOS and geographic releases
still need exact publisher bytes or private recovery. Use UGDATA_CACHE_DIR and
UGDATA_SNAPSHOT_DIR or explicit paths. Keep a compatible trusted wheel with
historical archives. [Backup and restore](snapshots.md) · [Cache recovery](cache.md)
