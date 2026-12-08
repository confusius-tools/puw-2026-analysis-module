# AGENTS.md

Marimo slide deck for the PUW 2026 "Analysis & open-source tools" module. See
`README.md` for the full workflow (edit/present/export/check).

## Project layout

- `slides.py` — the deck itself (marimo notebook). Each cell with visible
  output is a slide. Keep demo settings and calls local to the slide that
  first uses them; shared imports and the plot theme live in its last cell.
- `src/puw_2026_analysis_module/` — shared helpers: layout, figure renderers,
  Eiffel Tower registration simulation.
- `layouts/slides.slides.json` — marimo slide-type/speaker-note settings, must
  stay in Git.
- `assets/` — figures, with sources recorded in `assets/SOURCES.md`.
- `data/` — local only, not bundled; `just prepare` precomputes what the
  slides load from it; only add data you have permission to
  share.

## Working with the deck

- Run everything from the repository root (`uv run marimo edit slides.py`,
  etc.) so asset and layout paths resolve.
- Use `uv run marimo check slides.py` to validate the notebook after edits.
- If a shared-helper edit leaves a figure stale, clear `__marimo__/cache/` and
  rerun.
- `slides.py` is a draft outline, not finished teaching material — don't
  assume cells are complete or polished.
- Speaker notes are embedded in HTML exports: never put private information
  in them.

## Pairing on a running notebook

The user often has the deck open in a running marimo server (typically
`http://localhost:2718/`). Prefer inspecting and executing code in that live
session over guessing from `slides.py` alone.

- Use the `marimo-pair` skill; run code with
  `uv run marimo pair execute --url http://localhost:2718/ --file -`, with the
  token in the `MARIMO_TOKEN` environment variable.
- The token changes on every server start. **Ask the user for the token (and
  URL if different) before connecting**; never hardcode or commit it, and don't
  write it into any file.
- Once connected, send a short, fun `mo.status.toast(...)` to tell the user
  you're ready to pair.
- Edits made through the session change the running notebook; make sure the
  result is also saved to `slides.py`.

## Conventions

Follow standard Python project conventions: `uv` for dependency management,
`ruff` for linting, absolute imports, NumPy-style docstrings. Add analysis
packages with `uv add` only when a worked example actually needs them.
