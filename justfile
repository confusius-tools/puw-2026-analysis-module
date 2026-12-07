default:
    just --list

edit:
    uv run marimo edit slides.py

present:
    uv run marimo run slides.py

# Precompute everything the slides load from data/.
prepare: iq-maps rest-fc

# Precompute the IQ hands-on maps into data/ (~15 min, needs the network).
iq-maps:
    uv run python -m puw_2026_analysis_module.iq_maps

# Precompute the group connectivity of the FC hands-on into data/ (~10 min, ~9 GB RAM).
rest-fc:
    uv run python -m puw_2026_analysis_module.rest_fc
