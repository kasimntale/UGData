# Installation

UGData [0.1.0 is published on production PyPI](https://pypi.org/project/ugdata/0.1.0/).
Use Python 3.10 or newer. A source checkout is not required.

Inside an activated virtual environment, the public installation commands are:

```shell
pip install ugdata
pip install "ugdata[geo]"
```

The second command adds optional GIS. The platform examples below name the
environment's Python explicitly, so activation is optional.

## Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install ugdata
.\.venv\Scripts\python.exe -c "import ugdata; print(ugdata.__version__)"
```

Activation is optional because these commands name the environment interpreter.

## macOS and Linux

```shell
python3 -m venv .venv
.venv/bin/python -m pip install ugdata
.venv/bin/python -c "import ugdata; print(ugdata.__version__)"
```

On Linux install the distribution's venv support if ensurepip is missing. For a
trusted local wheel, supply its actual filename and verify its checksum. Use
the environment interpreter whenever a guide says `python`.

Install `python -m pip install "ugdata[geo]"` for optional GIS from PyPI, or select
`[geo]` on an actual local wheel filename. Prefer compatible binary wheels. The
base package depends directly on pandas and imports GIS libraries only for GIS
operations. For an exact research environment select `ugdata==0.1.0` or
`ugdata[geo]==0.1.0` and retain dependency versions alongside the data release pins.

Contributors can install `.` or `.[geo]` from a reviewed checkout. Documentation
dependencies use `docs`, development uses `dev`, and notebook execution/plotting
use `notebooks`. Repository documentation edits after publication do not change
the immutable PyPI 0.1.0 artifacts. Never rebuild altered content for upload under
the same published version.

Hosted base/GIS tests passed on Windows x64, Ubuntu x86-64 and native Apple Silicon
macOS for Python 3.10–3.15. Local Windows and Ubuntu WSL checks also passed.
[Phase 7 results](https://github.com/kasimntale/UGData/blob/main/PHASE7_REPORT.md)
record the exact interpreter versions and runner images. Earlier macOS 14 arm64
dependency resolution is distinct from runtime testing on that deployment target.
Older macOS targets and Intel Macs remain unverified. [Contributing](contributing.md)
