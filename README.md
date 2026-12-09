# PUW 2026 — Analysis module

Marimo slides for the **Paris Ultrasound Workshop 2026** module
**Analysis & open-source tools**.

## Start editing

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then:

```sh
uv sync --locked
just prepare
uv run marimo edit slides.py
```

`just prepare` downloads the hands-on datasets and precomputes what is too slow to
run in the deck (the IQ maps, the group connectivity and the PCA of the freely
moving rat, about 35 min) into `data/`.

`uv sync` installs the local `puw_2026_analysis_module` package in editable mode.
Keep demo settings and calls in the slide that first uses them. Shared imports
and the plot theme are in the last cell of `slides.py`; the layout helpers, figure
renderers, and Eiffel Tower simulation live in `src/puw_2026_analysis_module/`.
Run the deck from the repository root so it can find its assets and layout.
If a shared helper edit leaves a figure stale, clear `__marimo__/cache/` and rerun.

Open the app preview to see the slides layout. Each cell with visible output
becomes a slide by default. Use the layout sidebar to set slide types and
speaker notes; marimo saves these settings in `layouts/`, which must stay in Git.

## Present

```sh
uv run marimo run slides.py
```

Navigate with the arrow keys; press `F` for fullscreen and `S` for speaker view.

## Export a static deck

```sh
just export    # build/index.html
just publish   # export, then push it to the gh-pages branch for GitHub Pages
```

The export runs every slide, so it needs what `just prepare` makes in `data/` and
downloads the datasets the slides use. Static HTML preserves rendered outputs, not live
Python interactivity: sliders, dropdowns and the napari buttons stay at their defaults.
Speaker notes are embedded in the export: do not put private information in them.

`just publish` replaces the `gh-pages` branch with a single commit holding the export.
GitHub Pages serves that branch (Settings → Pages → Deploy from a branch → `gh-pages`,
`/ (root)`).

## Check

```sh
uv run marimo check slides.py
```

`slides.py` contains a draft outline, not finished teaching material. Add analysis
packages with `uv add` when the worked example needs them. No dataset is bundled;
only add data you have permission to share.
