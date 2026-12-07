# Getting started

Use Python 3.10 or newer. Runtime checks used Python 3.12 on Windows and Ubuntu WSL. Obtain CPython from [Python downloads](https://www.python.org/downloads/). Check the installation with `py --version` on Windows or `python3 --version` on macOS/Linux.

Obtain the public source with Git, then run the platform-specific environment
commands in [installation](installation.md):

```shell
git clone https://github.com/kasimntale/UGData.git
cd UGData
```

The source checkout is available now; a public PyPI installation command still
depends on approved package publication.

1. Create a virtual environment following [installation](installation.md).
2. Install the local checkout or supplied wheel.
3. Discover metadata before loading observations.
4. Prepare verified snapshots for repeatable offline work.
5. Keep publisher attribution with exported results.

The [quickstart](quickstart.md) covers these operations. The 26 reviewed WDI releases
can be recovered anonymously from the pinned public snapshot archive. UBOS and
geographic artifacts require their publisher or a compatible private backup.
