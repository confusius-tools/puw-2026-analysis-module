"""Slide layout, colors, and image encoding."""

import asyncio
import base64
import io
import os
import threading
from functools import cache, wraps
from html import escape
from json import loads
from pathlib import Path
from types import SimpleNamespace

import confusius as cf
import marimo as mo
import matplotlib.pyplot as plt
import numpy as np

PANEL = "#0d0f0e"
ACCENT = "#ffd43b"
OUTLINE = "#4dd0e1"
# The red and cyan of the fixed/moving overlays, a little lighter for text.
FIXED = "#ff4d4d"
MOVING = "#00e5ff"
# The look of a card of the deck, as CSS.
CARD = "border: 1px solid #2b3548; border-radius: 12px; background: #111720"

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


def intro_figure(
    number: int,
    alt: str,
    *,
    href: str | None = None,
    labels_at: int | None = None,
):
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
    labels = "".join(
        f'<span class="intro-figure-label {label.get("kind", "")}" '
        f'style="position:absolute;left:{label["left"]}%;top:{label["top"]}%;'
        f'transform:{anchors.get(label.get("kind"), "translate(-50%, -50%)")};'
        f'font-size:{label["size"] * (1 if label.get("kind") in {"credit", "credit-right", "question", "operator"} else 1.18):g}cqw;'
        f'white-space:pre">{_slide_text(label["runs"])}</span>'
        for label in layout["labels"]
    )
    if labels_at is not None:
        labels = fragment(
            mo.Html(labels),
            labels_at,
            "fade-up intro-label-reveal",
            "position:absolute;inset:0;pointer-events:none",
        ).text
    return mo.Html(
        '<div class="intro-figure" style="position:relative;overflow:hidden;'
        'width:min(100%, 145cqh);aspect-ratio:16/9;margin:0 auto;line-height:1.15">'
        '<div style="position:absolute;inset:0;container-type:inline-size">'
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


def swap_stops(stops, start=0, *, hold_at=None):
    """Show stops one at a time, in one place on the slide.

    Each key press swaps to the next stop, with no slide transition. The first swap is
    at key press `start` (from 0). An intermediate stop at `hold_at` stays
    visible for one extra key press so a fragment can appear over it.
    """
    last = len(stops) - 1
    layers = []
    for step, stop in enumerate(stops):
        index = start + max(step - 1, 0)
        if hold_at is not None and step > hold_at:
            index += 1
        # The first stop shows until the first swap. The last stop stays.
        kind = "fade-out" if step == 0 else "" if step == last else "current-visible"
        if step == hold_at:
            stop = fragment(stop, index + 2, "fade-out", "transition: none")
            kind = ""
        layers.append(
            fragment(stop, index, kind, "grid-area: 1 / 1; transition: none").text
        )
    return mo.Html(f'<div class="slide-stops" style="display: grid">{"".join(layers)}</div>')


def intro_opioids(index, *, left, top, width):
    """Keep the GIF in one fragment while the collage frames swap underneath."""
    image = mo.image(
        INTRODUCTION_ASSETS / "opioids.gif",
        alt="Functional ultrasound map of the response to opioids",
        width="100%",
    )
    return fragment(
        image, index, "intro-overlay", f"left:{left}%;top:{top}%;width:{width}%"
    )


def intro_topic(title, frames, *, overlay=None, hold_at=None):
    """Present an intro topic with a fixed title and successive illustrations."""
    content = frames[0] if len(frames) == 1 else swap_stops(frames, hold_at=hold_at)
    overlay_html = "" if overlay is None else overlay.text
    return mo.Html(
        '<div role="heading" aria-level="1" style="font-family:var(--marimo-heading-font);'
        'font-size:clamp(1.8rem, 4.5cqw, 3.8rem);font-weight:700;'
        'line-height:1.12;margin:0 0 .35rem;text-align:left">'
        f'{escape(title)}</div><div class="intro-frames">'
        f"{content.text}{overlay_html}</div>"
    )


def row(items, justify="center", gap=3):
    """Put items side by side, each at its own width, centered on one line.

    `justify` is a CSS `justify-content` value, and `gap` is in rem.
    """
    items = "".join(f"<div>{item.text}</div>" for item in items)
    style = f"display: flex; justify-content: {justify}; align-items: center"
    return mo.Html(f'<div style="{style}; gap: {gap}rem">{items}</div>')


PARTS = (
    "Preamble",
    "Data acquisition",
    "Open-source software",
    "Standardization",
    "Registration",
    "Preprocessing",
    "Statistical analysis",
    "Go open",
)


def talk_outline(current):
    """The parts of the talk, with `current` highlighted: the slide that opens it.

    Parts before `current` are dimmed, so the audience sees how far the talk has got.

    Parameters
    ----------
    current : str
        One of `PARTS`.

    Returns
    -------
    marimo.Html
        The slide.
    """
    if current not in PARTS:
        raise ValueError(f"{current!r} is not a part of the talk: {PARTS}.")
    position = PARTS.index(current)
    items = []
    for index, part in enumerate(PARTS):
        if index == position:
            # The current part is the heading of the slide.
            items.append(
                '<div role="heading" aria-level="1" style="color:#e94b5f;'
                " font-size:1.45em; font-weight:700; border-left:5px solid #e94b5f;"
                f' padding-left:.7rem; margin-left:calc(-.7rem - 5px)">{part}</div>'
            )
        else:
            color = "#4a5668" if index < position else "#9fb7bc"
            items.append(f'<div style="color:{color}">{part}</div>')
    return mo.Html(
        '<div style="display:grid; justify-content:center; align-content:center;'
        " gap:1.2cqh; min-height:80cqh; font-family:var(--marimo-heading-font);"
        f' font-size:min(4.2cqw, 7cqh); line-height:1.2">{"".join(items)}</div>'
    )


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


def file_listing(lines, size=0.8):
    """Show a folder and its files as a card, in a fixed-width font.

    Parameters
    ----------
    lines : str
        The listing, as HTML: one file on each line.
    size : float, default: 0.8
        Size of the font, in em.

    Returns
    -------
    marimo.Html
        The card.
    """
    style = f"{CARD}; margin: 0; padding: 1rem 1.4rem; font-size: {size}em; line-height: 1.55"
    return mo.Html(f'<pre style="{style}">{lines}</pre>')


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


def show_progress_in_marimo():
    """Make ConfUSIus show its registration progress in the output of a marimo cell.

    With `show_progress=True`, ConfUSIus draws for a terminal, for Jupyter or for a
    matplotlib window. A marimo cell shows none of them while it runs. After this
    call, `register_volume` draws its live figure in the output of the cell, and
    `register_volumewise` shows a marimo progress bar.
    """
    # ponytail: patches ConfUSIus in place. Delete when ConfUSIus knows marimo.
    from confusius.registration.progress import MatplotlibRegistrationProgressPlotter

    def render(plotter):
        buffer = io.BytesIO()
        plotter.figure.savefig(buffer, format="png", dpi=110)
        # A data URL, like `fig_data_url`: no blank between two states of the figure.
        picture = mo.image(
            data_url(buffer.getvalue()),
            style={"max-width": "100%", "max-height": "46cqh"},
        ).center()
        # The figure goes under what the cell showed before the registration, such as
        # a title: it is added once, then replaced in place.
        if getattr(plotter, "_in_cell", False):
            mo.output.replace_at_index(picture, -1)
        else:
            mo.output.append(picture)
            plotter._in_cell = True

    def close(plotter):
        render(plotter)
        plt.close(plotter.figure)

    MatplotlibRegistrationProgressPlotter._render = render
    MatplotlibRegistrationProgressPlotter.close = close

    # A second call must wrap the function of ConfUSIus, not the wrapper.
    original = getattr(
        cf.registration.register_volumewise,
        "__wrapped__",
        cf.registration.register_volumewise,
    )

    @wraps(original)
    def register_volumewise(
        data, *, show_progress=True, progress_reporter=None, **options
    ):
        if not show_progress or progress_reporter is not None:
            return original(
                data,
                show_progress=show_progress,
                progress_reporter=progress_reporter,
                **options,
            )
        # marimo only draws from the thread of the cell. ConfUSIus reports each
        # volume there, and its own bar is updated from the threads of joblib.
        with mo.status.progress_bar(
            total=data.sizes["time"], title="Registering volumes"
        ) as bar:
            reporter = SimpleNamespace(
                frame_completed=lambda *_: bar.update(), close=lambda: None
            )
            return original(
                data, show_progress=False, progress_reporter=reporter, **options
            )

    cf.registration.register_volumewise = register_volumewise


# The task that lets Qt process its events. asyncio needs a reference to keep it.
_napari_events = None


def keep_napari_live():
    """Let napari windows respond while the notebook is idle.

    marimo runs no Qt event loop: a napari window opens from a cell and then
    freezes. This starts one task on the event loop of the kernel. The task lets Qt
    process its events 50 times per second, between the runs of the cells. A window
    still freezes while a cell runs.

    On WSL, napari then draws with the CPU. The GPU driver of WSL stopped the
    kernel once (2026-12-04) while napari compiled its shaders.
    """
    global _napari_events
    # Qt must stay in the main thread, where only the kernel of the editor runs.
    in_editor = mo.app_meta().mode == "edit"
    if not in_editor or threading.current_thread() is not threading.main_thread():
        return
    if Path("/mnt/wslg").exists():
        # Mesa reads this when napari makes its first window.
        os.environ.setdefault("LIBGL_ALWAYS_SOFTWARE", "1")
    if _napari_events is not None and not _napari_events.done():
        return

    async def process_events():
        from qtpy.QtWidgets import QApplication

        while True:
            # napari makes the Qt application with its first viewer.
            if application := QApplication.instance():
                application.processEvents()
            await asyncio.sleep(0.02)

    _napari_events = asyncio.get_running_loop().create_task(process_events())
