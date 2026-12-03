# Contributing to UGData

Start in a checkout with Python 3.10 or newer. Create a virtual environment with `python -m venv .venv`. Activate it using `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in a POSIX shell.

```sh
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

Develop library modules in `src/ugdata/`. Add offline regression tests in `tests/` and record user-visible changes in the changelog. Describe the behavior change and actual checks run in a pull request.

## Dataset proposals

Run `python -m pytest integration` separately to compare a fresh download with the parsed table. This check requires the live publisher. Build distributions locally with `python -m build`.

Identify the original publisher and canonical source page. Record a documented publication date when available. For mutable APIs record the retrieval timestamp, any upstream update date, snapshot version, documented license terms, schema, retrieval method and artifact SHA-256. Record where each claim can be verified. Describe whether the proposal downloads directly, caches locally or redistributes a copy, and document the rights for that use. Keep proposals with unresolved provenance or rights out of the production registry.

Mark all invented records and payloads as synthetic, keep them under the test suite, and use reserved domains such as `.invalid` for fixture URLs. Tests must run offline.
