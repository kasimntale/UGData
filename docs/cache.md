# Inspecting and recovering local data

The **working cache** holds verified files used by `download`, `load` and `load_geo`. A **retained snapshot directory** holds separate, private recovery copies. Dataset IDs and versions identify releases in the installed catalog. Their full SHA-256 digests identify files. Multiple versions can reference a single file. The portable backup ZIP packages retained objects and their reviewed manifests. [Backup and restore](snapshots.md)

`UGDATA_CACHE_DIR` overrides the working directory. The platform defaults use LocalAppData on Windows, Library/Caches on macOS and the XDG cache location on Linux. `UGDATA_SNAPSHOT_DIR` overrides the private store, which defaults to `~/.ugdata/snapshots`. The software creates storage directories when writing. Users may select their own paths, including paths with Unicode characters. Keep retained backups in user-controlled storage and grant write access only to trusted users.

## Inventory and verification

```python
import ugdata as ug

report = ug.cache_report()
for role in ("cache", "retained"):
    store = report[role]
    print(role, store["path"], store["registered_bytes"], store["other_file_bytes"])
    for release in store["releases"]:
        entry = store["objects"][release["sha256"]]
        print(release["dataset_id"], release["version"], entry["status"], entry["bytes"])
```

`cache_report(cache_dir=..., source_dir=..., verify=True)` performs local inspection. `source_dir` selects the retained directory for this call. The default hashes each registered digest once per directory. Results distinguish `verified`, `corrupt`, `missing`, `unsafe` (such as a symbolic link) and `unreadable`. Set `verify=False` for a faster size inventory. Existing regular files then have status `present`. Each role reports logical file bytes. The scan does not traverse subdirectories or count filesystem allocation overhead. `other_entries` includes unrelated names and any staging files visible during the scan. An inventory is a point-in-time observation, so files may appear or disappear while other processes work.

## Explicit recovery or removal

```python
record = ug.info("population.national")
path = ug.recover_cache(record.id, record.version)
frame = ug.load(record.id, record.version, offline=True)
```

`recover_cache` refreshes a single missing or corrupt working object from the retained store. Pass `source_dir` and `cache_dir` to choose separate directories. Recovery returns a verified existing working file immediately. Otherwise it stages the retained bytes, verifies them against the selected manifest, and only then publishes or replaces the working file. An absent or changed retained copy raises an exception and leaves an existing damaged working file available for inspection. Copy damaged working bytes elsewhere first if they are needed as evidence after a successful recovery.

`ug.remove_cached(record.id, record.version)` removes only that working object's file and returns a boolean indicating whether it was present. If several registered releases share its digest, inspect the inventory and explicitly pass `include_shared=True` to remove their common working copy. Both operations protect the configured retained directory. A separately named directory containing a historical archive must be supplied as a retained source. Use explicit `cache_dir` only for working storage. Coordinate deliberate removal with active readers: a returned path remains under the owner's filesystem control.

There is no expiration schedule, eviction quota or background cleanup. Historical objects and unrelated files remain until their owner acts. Interrupted operations may leave a staging name beginning with `.ugdata-stage-` or an extraction staging directory. Stop active writers and inspect the directory before manually removing identified abandoned staging files. A filename's age alone cannot distinguish an interrupted writer from a slow writer.

## Concurrent access and storage failures

A cache miss stages a private file on the target volume, flushes and synchronizes it, verifies SHA-256, then publishes without overwriting an existing entry. Concurrent processes may fetch the same release twice. A writer which loses the publication race checks the winning file's digest. Downloads, recovery and restoration reject unexpected object links and special files. Windows verification briefly retries transient sharing denials. Permanent permission, free-space and read-only filesystem failures are reported to the caller. Ordinary errors clean up staging files. After a crash or power failure, run the integrity inventory and recover missing or corrupt working objects from a separate verified copy.

Snapshot import validates every archived manifest against the installed catalog, verifies every object and prechecks existing targets before installing any missing objects. Published files are individually atomic. A storage failure between publications can leave a subset of complete verified objects. Repeating the import completes it. On operating systems or filesystems that cannot publish exclusively, the write fails and the caller can select a supported local directory.
