"""Slide layout, colors, and image encoding."""

import base64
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


def intro_figure(number: int, alt: str, *, href: str | None = None):
    """Display workshop intro artwork with its original labels and credits."""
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
    anchors = {
        "vertical": "translate(-50%, -50%) rotate(-90deg)",
        "credit": "translateY(-100%)",
        "credit-right": "translate(-100%, -100%)",
    }
    # These five frames share an off-centre collage; crop them as a group so it stays still.
    x, y, width, height = (20, 14, 72, 84) if 3 <= number <= 7 else (0, 0, 100, 100)
    labels = "".join(
        f'<span class="intro-figure-label {label.get("kind", "")}" '
        f'style="position:absolute;left:{max(label["left"], x + 1)}%;top:{label["top"]}%;'
        f'transform:{anchors.get(label.get("kind"), "translate(-50%, -50%)")};'
        f'font-size:{label["size"] * (1 if label.get("kind") in {"credit", "credit-right", "question", "operator"} else 1.18):g}cqw;'
        f'white-space:pre">{_slide_text(label["runs"])}</span>'
        for label in layout["labels"]
    )
    # Keep geometry in the output so it also fits when the live deck has stale CSS.
    max_width = 128 * width / height
    return mo.Html(
        '<div class="intro-figure" style="position:relative;overflow:hidden;'
        f'width:min(100%, {max_width:g}cqh, {max_width:g}vh);'
        f'aspect-ratio:{16 * width}/{9 * height};margin:0 auto;line-height:1.15">'
        '<div style="position:absolute;container-type:inline-size;'
        f'width:{10000 / width:g}%;left:{-100 * x / width:g}%;top:{-100 * y / height:g}%">'
        f"{image}{labels}</div></div>"
    )


def fig_png(fig, dpi=140):
    """Render a figure to PNG bytes and close it."""
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=dpi)
    plt.close(fig)
    return buffer.getvalue()


def fig_data_url(fig, dpi=140):
    """Render a figure to a PNG data URL and close it.

    Interactive slides use it in place of `mo.image(fig_png(fig))`: marimo serves PNG
    bytes as a virtual file, which loads after the output swaps and blanks the
    picture for a frame.
    """
    return data_url(fig_png(fig, dpi))


def data_url(picture, kind="png"):
    """Encode picture bytes, such as a PNG or an animated WebP, as a data URL."""
    return f"data:image/{kind};base64," + base64.b64encode(picture).decode()


def code_block(code):
    """Show Python code as a code block sized to the slide width.

    Slides use it in place of `mo.show_code`, which shows the whole cell, including
    the code that lays out the slide. The `fit-code` class of the theme sizes the
    code to the slide, so a line never overflows.
    """
    # Not an indented f-string: mo.md would dedent it unevenly around code's lines.
    block = mo.md("```python\n" + code.strip() + "\n```")
    return mo.Html(f'<div class="fit-code">{block.text}</div>')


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


def intro_topic(title, frames):
    """Present an intro topic with a fixed title and successive illustrations."""
    return mo.Html(
        '<div role="heading" aria-level="1" style="font-family:var(--marimo-heading-font);'
        'font-size:clamp(1.8rem, 4.5cqw, 3.8rem);font-weight:700;'
        'line-height:1.12;margin:0 0 .35rem;text-align:left">'
        f'{escape(title)}</div><div class="intro-frames">{swap_stops(frames).text}</div>'
    )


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
