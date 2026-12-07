# Installation

Commands run from the checkout. No public PyPI release is assumed. `python -m pip install ugdata` becomes a route only after approved publication.

## Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -c "import ugdata; print(ugdata.__version__)"
```

Activation is optional because these commands name the environment interpreter.

## macOS and Linux

```shell
python3 -m venv .venv
.venv/bin/python -m pip install .
.venv/bin/python -c "import ugdata; print(ugdata.__version__)"
```

On Linux install the distribution's venv support if ensurepip is missing. For a supplied wheel replace `.` with its actual filename and verify its checksum. Use the environment interpreter whenever a guide says `python`.

Install `python -m pip install ".[geo]"` for optional GIS from this checkout, or select `[geo]` on the actual local wheel filename. Prefer compatible binary wheels. The base package depends directly on pandas and imports GIS libraries only for GIS operations. Documentation dependencies use `docs`, development uses `dev`, notebook execution and plotting use `notebooks`.

Hosted base/GIS tests passed on Windows x64, Ubuntu x86-64 and native Apple Silicon
macOS for Python 3.10–3.15. Local Windows and Ubuntu WSL checks also passed.
[Phase 7 results](https://github.com/kasimntale/UGData/blob/main/PHASE7_REPORT.md)
record the exact interpreter versions and runner images. Earlier macOS 14 arm64
dependency resolution is distinct from runtime testing on that deployment target.
Older macOS targets and Intel Macs remain unverified. [Contributing](contributing.md)
