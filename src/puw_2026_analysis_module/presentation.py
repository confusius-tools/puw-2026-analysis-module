"""Slide layout, colors, and image encoding."""

import io
from functools import cache
from html import escape
from json import loads
from pathlib import Path

import marimo as mo
import matplotlib.pyplot as plt
import numpy as np

PANEL = "#0d0f0e"
ACCENT = "#ffd43b"
OUTLINE = "#4dd0e1"
# The red and cyan of the fixed/moving overlays, a little lighter for text.
FIXED = "#ff4d4d"
MOVING = "#00e5ff"

INTRODUCTION_ASSETS = Path("assets/jc-introduction")


@cache
def _introduction_layout():
    return loads((INTRODUCTION_ASSETS / "layout.json").read_text(encoding="utf-8"))


def _slide_text(runs):
    """Keep the original emphasis in the imported slide text."""
    tags = {True: "strong", "strike": "s", "subtitle": "small"}
    parts = []
    for text, emphasis in runs:
        tag = tags.get(emphasis)
        safe_text = escape(text)
        parts.append(f"<{tag}>{safe_text}</{tag}>" if tag else safe_text)
    return "".join(parts)


def powerpoint_slide(number: int, alt: str, *, href: str | None = None):
    """Display a slide from the workshop's PowerPoint introduction."""
    layout = _introduction_layout()[str(number)]
    path = INTRODUCTION_ASSETS / f"slide-{number:02d}.webp"
    image = mo.image(
        path,
        alt=alt,
        width="100%",
        style={"display": "block", "height": "auto", "margin": "0"},
    ).text
    if href is not None:
        image = f'<a href="{escape(href, quote=True)}" target="_blank" rel="noopener">{image}</a>'
    kind = " is-divider" if layout.get("divider") else ""
    section = escape(layout["section"])
    title = _slide_text(layout["title"])
    labels = "".join(
        f'<span class="powerpoint-label {label.get("kind", "")}" '
        f'style="left:{label["left"]}%;top:{label["top"]}%;'
        f'font-size:{label["size"]}cqw">{_slide_text(label["runs"])}</span>'
        for label in layout["labels"]
    )
    return mo.Html(
        f'<div class="powerpoint-slide{kind}">{image}'
        f'<h2><span class="powerpoint-section">{section}</span>{title}</h2>'
        f"{labels}</div>"
    )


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


def powerpoint_build(slides):
    """Keep the successive builds of one PowerPoint topic on one Marimo page."""
    return mo.Html(f'<div class="powerpoint-build">{swap_stops(slides).text}</div>')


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
