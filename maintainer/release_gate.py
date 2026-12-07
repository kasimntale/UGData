"""Fail closed before public package publication until reviewed recovery is configured."""

import ugdata as ug
from ugdata.releases import REVIEWED_ASSETS


def main():
    expected = {(r.id, r.version) for r in ug.list_datasets() if r.retrieval.adapter == "wdi"}
    covered = {key for asset in REVIEWED_ASSETS for key in asset.releases}
    if ug.__version__ != "0.1.0" or covered != expected:
        raise RuntimeError(
            "Publication gate requires version 0.1.0 and reviewed public WDI asset pins. "
            "Complete authorized publication and actual public recovery before retrying."
        )
    print("Version and reviewed WDI catalog coverage passed. External approvals still apply.")


if __name__ == "__main__":
    main()
