default:
    just --list

edit:
    uv run marimo edit slides.py

present:
    uv run marimo run slides.py

# Precompute the IQ hands-on maps into data/ (~15 min, needs the network).
iq-maps:
    uv run python -m puw_2026_analysis_module.iq_maps
