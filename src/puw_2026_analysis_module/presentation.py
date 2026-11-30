"""Slide layout, colors, and image encoding."""

import io

import marimo as mo
import matplotlib.pyplot as plt
import numpy as np

PANEL = "#0d0f0e"
ACCENT = "#ffd43b"
OUTLINE = "#4dd0e1"
# The red and cyan of the fixed/moving overlays, a little lighter for text.
FIXED = "#ff4d4d"
MOVING = "#00e5ff"


def fig_png(fig, dpi=140):
    """Render a figure to PNG bytes and close it."""
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=dpi)
    plt.close(fig)
    return buffer.getvalue()


def affine_latex(affine, previous=None):
    """Write an affine as a LaTeX matrix.

    The entries that differ from `previous` get the accent color.
    """
    # Round away float noise; adding 0.0 turns -0.0 into 0.0.
    affine = np.round(affine, 3) + 0.0
    previous = affine if previous is None else np.round(previous, 3) + 0.0

    def entry(value, before):
        text = np.format_float_positional(value, trim="-")
        return text if value == before else rf"\textcolor{{{ACCENT}}}{{{text}}}"

    rows = r" \\ ".join(
        " & ".join(entry(value, before) for value, before in zip(row, row_before))
        for row, row_before in zip(affine, previous)
    )
    return r"\begin{bmatrix} " + rows + r" \end{bmatrix}"


def fragment(content, index, kind="", style=""):
    """Wrap content in a reveal.js fragment, shown at key press `index` (from 0).

    Fragments with the same index change together. `kind` is an optional reveal.js
    fragment class, for example "current-visible".
    """
    return mo.Html(
        f'<div class="fragment {kind}" data-fragment-index="{index}" style="{style}">'
        f"{content.text}</div>"
    )


def swap_stops(stops, start=0):
    """Show stops one at a time, in one place on the slide.

    Each key press swaps to the next stop, with no slide transition. The first swap is
    at key press `start` (from 0): a stop can show its own fragments before that.
    """
    last = len(stops) - 1
    layers = [
        fragment(
            stop,
            start + max(step - 1, 0),
            # The first stop shows until the first swap. The last stop stays.
            "fade-out" if step == 0 else "" if step == last else "current-visible",
            "grid-area: 1 / 1; transition: none",
        ).text
        for step, stop in enumerate(stops)
    ]
    return mo.Html(f'<div style="display: grid">{"".join(layers)}</div>')


def row(items, justify="center", gap=3):
    """Put items side by side, each at its own width, centered on one line.

    `justify` is a CSS `justify-content` value, and `gap` is in rem.
    """
    items = "".join(f"<div>{item.text}</div>" for item in items)
    style = f"display: flex; justify-content: {justify}; align-items: center"
    return mo.Html(f'<div style="{style}; gap: {gap}rem">{items}</div>')


def captioned(picture, caption, height="50cqh"):
    """A picture or a film, above a short caption."""
    return mo.vstack(
        [
            mo.image(picture, height=height),
            mo.md(f"<span style='font-size: 0.8em'>{caption}</span>"),
        ],
        align="center",
        gap=0.5,
    )


def loop_film(pictures):
    """Make a looping film (an animated WebP) from the pictures of a search.

    The film keeps at most 36 pictures. It shows the first one for 0.5 seconds, the
    search for 1 second, and the last one for 1 second.
    """
    steps = np.unique(np.linspace(0, len(pictures) - 1, 36).round().astype(int))
    between = max(len(steps) - 2, 1)
    film = io.BytesIO()
    pictures[0].save(
        film,
        format="WEBP",
        save_all=True,
        append_images=[pictures[step] for step in steps[1:]],
        duration=[500] + [round(1000 / between)] * (len(steps) - 2) + [1000],
        loop=0,
    )
    return film.getvalue()
