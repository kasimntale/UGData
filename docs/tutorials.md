# Research tutorials

Run from the source checkout after preparing verified local snapshots. Each workflow uses offline=True. The ordinary site build compiles examples and requires no data or live publisher.

`python examples/research_tutorials.py --cache-dir PATH` runs all base workflows. Add `--geo --plots` for GIS and optional plotting.

Install `python -m pip install -e '.[notebooks]'` for notebook execution and plots. Add the geo extra for historical boundaries.

- [Uganda population trends](tutorials/population.md)
- [Uganda economic indicators](tutorials/economy.md)
- [Digital transformation](tutorials/digital.md)
- [Population projections](tutorials/projections.md)
- [Historical geographic analysis](tutorials/historical_geography.md)
- [Reproducible research](tutorials/reproducibility.md)

## Notebooks

Three cleared notebooks in notebooks/ cover population, economic/digital comparison, and historical geography. Start Jupyter from the checkout with its Python environment. Set UGDATA_CACHE_DIR to a prepared verified cache. Run `python -m maintainer.notebooks --cache-dir PATH` to execute all notebooks offline. Install `.[notebooks,geo]` first.
