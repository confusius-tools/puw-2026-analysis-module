default:
    just --list

edit:
    uv run marimo edit slides.py

present:
    uv run marimo run slides.py

# Precompute everything the slides load from data/.
prepare: iq-maps rest-fc freely-moving-pca

# Precompute the IQ hands-on maps into data/ (~15 min, needs the network).
iq-maps:
    uv run python -m puw_2026_analysis_module.iq_maps

# Precompute the group connectivity of the FC hands-on into data/ (~10 min, ~9 GB RAM).
rest-fc:
    uv run python -m puw_2026_analysis_module.rest_fc

# Precompute the PCA of the freely moving rat hands-on into data/ (~8 min).
freely-moving-pca:
    uv run python -m puw_2026_analysis_module.freely_moving_pca

# Export the deck as static HTML into build/ (runs every slide; interactive controls freeze at their defaults).
export:
    uv run marimo export html slides.py -o build/index.html -f

# Publish the static export on GitHub Pages: the gh-pages branch holds it alone.
publish: export
    #!/usr/bin/env bash
    set -euo pipefail
    # One commit with the export only, made without checking out the branch and
    # replaced at each publication. .nojekyll: GitHub Pages serves the file as is.
    page=$(git hash-object -w build/index.html)
    empty=$(git hash-object -w --stdin < /dev/null)
    tree=$(printf '100644 blob %s\t.nojekyll\n100644 blob %s\tindex.html\n' "$empty" "$page" | git mktree)
    commit=$(git commit-tree "$tree" -m "Publish the slides of $(git describe --always --dirty)")
    git push --force origin "$commit:refs/heads/gh-pages"
