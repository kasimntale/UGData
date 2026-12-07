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

Windows x64 and Ubuntu x86-64 under WSL have runtime evidence. Native macOS and hosted CI remain unverified. Earlier dependency resolution covered macOS 14 arm64. Older deployment targets need verification. [Contributing](contributing.md)
