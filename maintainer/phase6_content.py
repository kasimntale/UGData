"""Generate maintained tutorial documents and cleared beginner notebooks."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TUTORIALS = [
    (
        "population",
        "Uganda population trends",
        "population.national",
        "Load 2000–2025 estimates and inspect their historical trend.",
        "These are World Bank midyear estimates. Revisions and methodology changes can "
        "affect comparisons. The population column is nullable integer persons.",
    ),
    (
        "economy",
        "Uganda economic indicators",
        "economy.gdp",
        "Compare annual GDP, inflation and modelled unemployment.",
        "GDP is current US dollars, inflation is an annual rate, and unemployment is a "
        "modelled labour-market share. Separate units require separate axes. Preserve "
        "nulls. A time-series association does not establish causation.",
    ),
    (
        "digital",
        "Digital transformation",
        "technology.internet_usage",
        "Compare internet use, electricity access and mobile subscriptions.",
        "Subscriptions per 100 people can exceed 100. Internet and electricity access "
        "are shares with distinct populations and methodology. Preserve original providers, "
        "including ITU for telecommunications.",
    ),
    (
        "projections",
        "Population projections",
        "population.projections",
        "Select verified district and city labels, then aggregate city totals safely.",
        "These are midyear projections for 2025–2050. Choose one sex category and one "
        "geographic level. Districts and cities overlap with subregional categories. "
        "The source names are compound keys with area type and parent.",
    ),
    (
        "historical_geography",
        "Historical geographic analysis",
        "geography.regions",
        "Inspect 2017 regions, measure ellipsoidal area and locate an example coordinate.",
        "Coordinates in this example identify demonstration points. The 2017 third-party "
        "polygons are approximate. Polygon surface is not official land area. The "
        "209,005.97 versus 241,512.37 km² national comparison is unresolved. "
        "Geodesic distance measures a straight path, with no travel-time interpretation.",
    ),
    (
        "reproducibility",
        "Reproducible research",
        "population.national",
        "Record the reviewed version and checksum, export with notices and restore privately.",
        "Keep the compatible trusted wheel with the archive. Exported data and its JSON "
        "sidecar are two files. Keep both and verify the exported digest. A private backup "
        "does not authorize public mirroring of every dataset.",
    ),
]


def main():
    folder = ROOT / "docs" / "tutorials"
    folder.mkdir(exist_ok=True)
    setup = (
        "from pathlib import Path\nfrom tempfile import TemporaryDirectory\n"
        "import ugdata as ug\n"
        "from examples.research_tutorials import "
    )
    listing = [
        "# Research tutorials",
        "",
        "Run from the source checkout after preparing "
        "verified local snapshots. Each workflow uses offline=True. The ordinary "
        "site build compiles examples and requires no data or live publisher.",
        "",
        "`python examples/research_tutorials.py --cache-dir PATH` runs all base "
        "workflows. Add `--geo --plots` for GIS and optional plotting.",
        "",
        "Install `python -m pip install -e '.[notebooks]'` for notebook execution "
        "and plots. Add the geo extra for historical boundaries.",
        "",
    ]
    codeblocks = {}
    for fn, title, dataset, objective, limitations in TUTORIALS:
        code = setup + fn + "\n\n"
        code += "# Use a directory populated by verified download or snapshot restoration.\n"
        code += 'cache = Path("prepared-cache")\noptions = dict(cache_dir=cache, offline=True)\n'
        if fn == "reproducibility":
            code += (
                "with TemporaryDirectory() as output:\n"
                "    frame = reproducibility(options, Path(output))\n"
            )
        else:
            code += f"frame = {fn}(options)\nprint(frame.head())\n"
        codeblocks[fn] = code
        text = f"# {title}\n\n{objective}\n\n"
        text += "## Requirements\n\nInstall the local UGData build. "
        text += "Include the geo extra. " if fn == "historical_geography" else ""
        text += "Prepare the required reviewed datasets in a cache using downloads or "
        text += "private snapshot restoration. Run from the checkout so examples is importable.\n\n"
        text += f"```python\n{code}```\n\n"
        if fn == "population":
            text += "For an optional plot install matplotlib, then run "
            text += "`frame.plot(x='year', y='population', ylabel='Estimated persons')`.\n\n"
        elif fn == "historical_geography":
            text += "With matplotlib installed, `frame.boundary.plot()` draws the "
            text += "historical region outlines.\n\n"
        text += "## Interpretation\n\n" + limitations + "\n\n"
        text += f"Inspect `ug.info('{dataset}')` for the reviewed methodology, version, "
        text += "original providers, retrieval timestamp and attribution. Results are "
        text += "printed by the executed workflow. The documentation stores no invented values.\n\n"
        text += f"[Reviewed dataset and citation](../catalog.md#{dataset.replace('.', '')}) "
        text += "· [Licensing](../licensing.md) · [Reproduction](../offline.md)\n"
        if fn == "economy":
            text += (
                "\nAdditional series citations use [inflation](../catalog.md#economyinflation) "
                "and [modelled unemployment](../catalog.md#economyunemployment).\n"
            )
        if fn == "digital":
            text += (
                "\nAdditional series citations use "
                "[electricity access](../catalog.md#infrastructureelectricity_access) "
                "and [mobile subscriptions](../catalog.md#technologymobile_subscriptions).\n"
            )
        (folder / f"{fn}.md").write_text(text, encoding="utf-8")
        listing.append(f"- [{title}](tutorials/{fn}.md)")
    listing += [
        "",
        "## Notebooks",
        "",
        "Three cleared notebooks in notebooks/ cover population, "
        "economic/digital comparison, and historical geography. Start Jupyter from "
        "the checkout with its Python environment. Set UGDATA_CACHE_DIR to a prepared "
        "verified cache. Run `python -m maintainer.notebooks --cache-dir PATH` "
        "to execute all notebooks offline. Install `.[notebooks,geo]` first.",
    ]
    (ROOT / "docs" / "tutorials.md").write_text("\n".join(listing) + "\n", encoding="utf-8")
    notebook_dir = ROOT / "notebooks"
    notebook_dir.mkdir(exist_ok=True)
    groups = [
        ("population", ["population"]),
        ("indicators", ["economy", "digital"]),
        ("historical-geography", ["historical_geography"]),
    ]
    for name, functions in groups:
        cells = [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    f"# {name.replace('-', ' ').title()}\n",
                    "Uses reviewed data from UGDATA_CACHE_DIR with network access disabled.\n",
                    "Run from the checkout. See docs/tutorials.md for citations and limitations.",
                ],
            }
        ]
        for fn in functions:
            tutorial = next(row for row in TUTORIALS if row[0] == fn)
            cells.append(
                {
                    "cell_type": "markdown",
                    "metadata": {},
                    "source": [tutorial[3] + "\n", tutorial[4]],
                }
            )
            code = (
                "import os\nfrom pathlib import Path\n\n"
                f"from examples.research_tutorials import {fn}\n\n"
                'options = dict(offline=True, cache_dir=Path(os.environ["UGDATA_CACHE_DIR"]))\n'
                f"frame = {fn}(options)\nframe.head()\n"
            )
            cells.append(
                {
                    "cell_type": "code",
                    "metadata": {},
                    "source": code.rstrip().splitlines(True),
                    "outputs": [],
                    "execution_count": None,
                }
            )
        data = {
            "cells": cells,
            "metadata": {
                "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}
            },
            "nbformat": 4,
            "nbformat_minor": 5,
        }
        for i, cell in enumerate(cells):
            cell["id"] = f"cell-{i}"
        (notebook_dir / f"{name}.ipynb").write_text(
            json.dumps(data, indent=2) + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()
