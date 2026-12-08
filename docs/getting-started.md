# Getting started

Use Python 3.10 or newer. Runtime checks used Python 3.12 on Windows and Ubuntu WSL. Obtain CPython from [Python downloads](https://www.python.org/downloads/). Check the installation with `py --version` on Windows or `python3 --version` on macOS/Linux.

Create a virtual environment using the platform-specific commands in
[installation](installation.md), then run `python -m pip install ugdata`.
Select `"ugdata[geo]"` for optional geographic operations.

Contributors can obtain the public source separately:

```shell
git clone https://github.com/kasimntale/UGData.git
cd UGData
```

UGData 0.1.0 is available from production PyPI; a checkout is optional.

1. Create a virtual environment following [installation](installation.md).
2. Install UGData from PyPI, or use a trusted local wheel.
3. Discover metadata before loading observations.
4. Prepare verified snapshots for repeatable offline work.
5. Keep publisher attribution with exported results.

The [quickstart](quickstart.md) covers these operations. The 26 reviewed WDI releases
can be recovered anonymously from the pinned public snapshot archive. UBOS and
geographic artifacts require their publisher or a compatible private backup.
