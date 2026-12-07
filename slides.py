import marimo

__generated_with = "0.25.2"
app = marimo.App(
    width="full",
    app_title="PUW 2026 — fUSI analysis & open-source tools",
    layout_file="layouts/slides.slides.json",
    css_file="theme.css",
)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="display:grid; align-content:center; gap:1.2rem; padding:8cqh 1rem; text-align:center">
      <div style="color:#9fb7bc; font-size:clamp(.9rem, 2cqw, 1.4rem); font-weight:700; letter-spacing:.12em; text-transform:uppercase">Paris Ultrasound Workshop</div>
      <div role="heading" aria-level="1" style="font-family:var(--marimo-heading-font); font-size:clamp(2.75rem, 7cqw, 6.5rem); line-height:1.05; font-weight:700; text-align:center">fUSI analysis &amp;<br><span style="color:#e94b5f">open-source tools</span></div>
      <div style="color:#9fb7bc; font-size:clamp(1rem, 2cqw, 1.5rem)">9 December 2026</div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(intro_figure, intro_topic):
    intro_topic(
        "What can fUSI see?",
        [
            intro_figure(3, "Functional ultrasound time series, Macé 2011"),
            intro_figure(
                4,
                "Functional ultrasound time series and cortical map, Macé 2011 and Norman 2021",
            ),
            intro_figure(
                5,
                "Functional ultrasound research examples, Macé 2011, Norman 2021, and Mariani 2026",
            ),
            intro_figure(6, "Functional ultrasound applications including Demené 2018"),
            intro_figure(7, "Functional ultrasound applications including Bergel 2026"),
        ],
    )
    return


@app.cell(hide_code=True)
def _(intro_figure, intro_topic):
    intro_topic(
        "From animals to experiments",
        [
            intro_figure(8, "A lizard, human infant, chimpanzee, rat, and mouse"),
            intro_figure(9, "How do we image a mouse?"),
        ],
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # 1 · Principles of Neuroimaging

    ## What are brain images and how to analyse them

    - **Concepts:** Neuroimaging, fUSI data, Task-based, resting state
    - **Data description:** Space, Time, Contrast
    - **Analysis choices:** fUSI-BIDS standardisation → registration → denoising → statistics
    """)
    return


@app.cell(hide_code=True)
def _(intro_figure, intro_topic):
    intro_topic(
        "What is an image?",
        [
            intro_figure(11, "Introduction to imaging"),
            intro_figure(12, "Introduction to neuroimaging"),
            intro_figure(13, "Object and image: a lizard and its illustration"),
            intro_figure(14, "Imaging illustrated by Escher’s Reptiles"),
            intro_figure(15, "Imaging as a transform between spaces"),
            intro_figure(16, "Choosing image features that characterize the object"),
            intro_figure(17, "A hammer and a screw"),
        ],
    )
    return


@app.cell(hide_code=True)
def _(intro_figure, intro_topic):
    intro_topic(
        "What does the brain look like?",
        [
            intro_figure(18, "Introduction to neuroimaging"),
            intro_figure(19, "Introduction to neuroimaging"),
            intro_figure(20, "Animated brain anatomy"),
            intro_figure(21, "The Brain, with animated anatomy"),
            intro_figure(22, "The Brains, illustrated by J. Arthur Thompson"),
            intro_figure(23, "Mouse and human brain anatomy"),
        ],
    )
    return


@app.cell(hide_code=True)
def _(intro_figure, intro_topic):
    intro_topic(
        "From images to time series",
        [
            intro_figure(28, "A functional ultrasound slice"),
            intro_figure(29, "A functional ultrasound slice with a brain mask"),
            intro_figure(30, "An ultrasound image becomes a voxel-by-time carpet plot"),
            intro_figure(
                31, "Carpet plots for resting, epilepsy, pharmacology, and task"
            ),
        ],
    )
    return


@app.cell(hide_code=True)
def _(intro_figure, intro_topic):
    intro_topic(
        "From neurons to blood vessels",
        [
            intro_figure(33, "A single neuron"),
            intro_figure(34, "Multiple neurons"),
            intro_figure(35, "A brain-shaped network"),
            intro_figure(36, "A network and brain tissue"),
            intro_figure(37, "Network and microscopic vasculature"),
            intro_figure(38, "Network and magnified vasculature"),
            intro_figure(39, "Network, vasculature, and animated microscopy"),
        ],
    )
    return


@app.cell(hide_code=True)
def _(intro_figure, intro_topic):
    intro_topic(
        "Predicting the blood-flow response",
        [
            intro_figure(
                40,
                "Events convolved with a hemodynamic response yield a predicted signal",
            ),
            intro_figure(41, "Animated brain response and its time course"),
        ],
    )
    return


@app.cell(hide_code=True)
def _(intro_figure, intro_topic):
    intro_topic(
        "Task vs. rest",
        [
            intro_figure(42, "Task versus rest: task carpet plot"),
            intro_figure(43, "Task windows and a mean image"),
            intro_figure(44, "Task windows and mean time courses"),
            intro_figure(
                45,
                "Brain activity map, linked to the source animation",
                href="https://drive.google.com/file/d/19H4BA8Smx9cys4dweUdTFhjH-2hOiNQe/view",
            ),
        ],
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Multimodality

    ## Plato’s cave 2.0
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="width:4.5rem; height:5px; border-radius:2px; background:var(--primary); margin:0 auto 1rem"></div>
      <div role="heading" aria-level="1" style="font-family:var(--marimo-heading-font); font-size:clamp(2.75rem, 8cqw, 7rem); font-weight:700; line-height:1.1; text-align:center">Data acquisition</div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # What makes a fUSI system?
    """)
    return


@app.cell(hide_code=True)
def _(Path, mo):
    def _card(photo, label, alt):
        image = mo.image(
            Path("assets") / f"{photo}.webp",
            alt=alt,
            width="100%",
            style={"display": "block", "margin": "0"},
        ).text
        return f"""
        <div style="flex:1; min-width:0; padding:.6rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:center">
          <div style="width:100%; overflow:hidden; border-radius:8px">{image}</div>
          <div style="margin-top:.4rem"><strong>{label}</strong></div>
        </div>"""

    _arrow = '<div style="align-self:center; color:#f5c2ca; font-size:1.5em">+</div>'
    _cards = _arrow.join(
        _card(*item)
        for item in (
            ("probe-iconeus-linear", "Ultrasound probe", "Iconeus linear probe"),
            ("verasonics-nxt", "Scanner", "Verasonics Vantage NXT scanner"),
            (
                "software-iconeus-icoscan",
                "Acquisition software",
                "IcoScan acquisition software",
            ),
        )
    )
    mo.md(f"""
    # Probe, scanner & software

    <span class="acquisition-cut" hidden></span>

    <div style="display:flex; gap:.6rem; margin:1.5rem 0">{_cards}</div>
    """)
    return


@app.cell(hide_code=True)
def _(Path, mo, swap_stops):
    def _probe_card(photo, name, fov, description):
        image = mo.image(
            Path("assets") / f"{photo}.webp",
            alt=f"Iconeus {name} probe (example)",
            width="100%",
            style={"display": "block", "margin": "0"},
        ).text
        diagram = mo.image(
            Path("assets") / f"probe-fov-{fov}.png",
            alt=description,
            width="100%",
            style={"display": "block", "margin": "0"},
        )
        views = swap_stops([mo.Html(image), diagram]).text
        return f"""
        <div style="min-width:0; padding:.6rem; border:2px solid #e94b5f; border-radius:12px; background:#111720">
          <div class="probe-views" style="width:100%; overflow:hidden; border-radius:8px">{views}</div>
          <div style="margin-top:.4rem; line-height:1.25; text-align:center"><strong>{name}</strong></div>
        </div>"""

    probe_cards = "".join(
        _probe_card(*probe)
        for probe in (
            (
                "probe-iconeus-linear",
                "Linear",
                "linear",
                "One 400 µm imaging slab over the Allen mouse brain",
            ),
            (
                "probe-iconeus-multiarray",
                "Stacked linear",
                "multiarray",
                "Four 400 µm slabs, spaced 2.1 mm centre to centre",
            ),
            (
                "probe-iconeus-rca",
                "Volumetric",
                "rca",
                "One volume over the Allen mouse brain with an illustrative 8.8 mm footprint",
            ),
        )
    )
    mo.md(f"""
    # Ultrasound probes

    <span class="acquisition-cut" hidden></span>

    <div style="display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); align-items:start; gap:.8rem; margin:1.5rem 0">{probe_cards}</div>

    - **Coverage:** One plane → several planes → full volume.
    - **Trade-off:** Less probe movement, more complex hardware and reconstruction.

    <small>Probe photos: [Iconeus](https://iconeus.com/products/probes/).</small>
    """)
    return


@app.cell(hide_code=True)
def _(Path, mo):
    def _card(photo, brand, model):
        image = mo.image(
            Path("assets") / f"{photo}.webp",
            alt=f"{brand} {model} scanner",
            width="100%",
            style={"display": "block", "margin": "0"},
        ).text
        return f"""
        <div style="min-width:0; padding:.5rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:center">
          <div style="width:100%; overflow:hidden; border-radius:8px">{image}</div>
          <div style="min-height:2.5em; margin-top:3px; line-height:1.05">
            <span style="color:#9fb7bc; font-size:.8em">{brand}</span><br><strong style="font-size:clamp(.75em, 1.5vw, 1em); overflow-wrap:anywhere">{model}</strong>
          </div>
        </div>"""

    cards = "".join(
        _card(*scanner)
        for scanner in (
            ("iconeus-one", "Iconeus", "Iconeus One"),
            ("verasonics-nxt", "Verasonics", "Vantage NXT"),
            ("visualsonics-vevo-f2xc", "VisualSonics", "Vevo F2xc"),
            ("us4us-us4r", "us4us", "us4R"),
            ("opensonics-openexplorer", "OpenSonics", "OpenExplorer"),
        )
    )
    mo.md(f"""
    # Ultrasound scanners

    <span class="acquisition-cut" hidden></span>

    <div style="display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); gap:.5rem; margin:1.5rem 0">{cards}</div>

    **Probe compatibility?** · **Frequency and pulse rate?** · **Scan software and data export?** · **Fit and sync with other equipment?**
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    def _workflow_cell(text, *, header=False, centered=False, available=False):
        tag = "th" if header else "td"
        scope = ' scope="col"' if header else ""
        align = "center" if centered else "left"
        tint = "background-color:#173229;" if available else ""
        return f'<{tag}{scope} style="padding:.3rem 1rem; text-align:{align}; border-bottom:1px solid #2b3548; {tint}">{text}</{tag}>'

    _workflow_rows = "".join(
        "<tr>"
        + _workflow_cell(scanner, available=available)
        + _workflow_cell(software, available=available)
        + _workflow_cell(
            '<span style="color:#75efbd">✓ Available</span>'
            if available
            else '<span style="color:#ffd43b" aria-label="Unconfirmed">?</span>',
            centered=True,
            available=available,
        )
        + "</tr>"
        for scanner, software, available in (
            ("Iconeus One", "Iconeus", True),
            ("Verasonics", "AUTC (proprietary) / EffUSIve (open-source)", True),
            ("VisualSonics Vevo F2xc", "VisualSonics", False),
            ("us4us us4R", "Your own / third-party software", False),
            ("OpenSonics OpenExplorer", "Your own / third-party software", False),
        )
    )

    mo.md(f"""
    # Acquisition software

    <span class="acquisition-cut" hidden></span>

    <div style="display:flex; gap:.6rem; margin:.8rem 0">
      <div style="flex:1; min-width:0; padding:.5rem .25rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:center; white-space:nowrap; font-size:.85em"><strong>Acquire</strong></div>
      <div style="align-self:center; color:#f5c2ca">→</div>
      <div style="flex:1; min-width:0; padding:.5rem .25rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:center; white-space:nowrap; font-size:.85em"><strong>Reconstruct</strong></div>
      <div style="align-self:center; color:#f5c2ca">→</div>
      <div style="flex:1; min-width:0; padding:.5rem .25rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:center; white-space:nowrap; font-size:.85em"><strong>Monitor</strong></div>
      <div style="align-self:center; color:#f5c2ca">→</div>
      <div style="flex:1; min-width:0; padding:.5rem .25rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:center; white-space:nowrap; font-size:.85em"><strong>Store</strong></div>
    </div>

    <table style="width:100%; margin:0 auto; text-align:left; border-collapse:collapse">
      <colgroup><col style="width:34%"><col style="width:46%"><col style="width:20%"></colgroup>
      <thead>
        <tr>{_workflow_cell("Scanner", header=True)}{_workflow_cell("Software", header=True)}{_workflow_cell("fUSI workflow", header=True, centered=True)}</tr>
      </thead>
      <tbody>{_workflow_rows}</tbody>
    </table>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Neuronavigation
    """)
    return


@app.cell(hide_code=True)
def _(Path, mo):
    mo.md(f"""
    # Neuronavigation?

    <span class="acquisition-cut" hidden></span>

    <div style="font-size:.85em; line-height:1.35"><strong>Whole-brain volume?</strong> Usually no need to target a plane during acquisition.<br><strong>Comparing 2D slices across animals?</strong> Use prior registration & landmarks to find the same plane.</div>

    <div style="width:min(100%, 116cqh); margin:.2rem auto">
      {mo.image(Path("assets/navigation-coronal-ccf.png"), alt="Doppler slices at CCF AP 4.8, 7.0, and 9.2 mm, above the matching filled Allen atlas labels", width="100%", style={"margin": "0", "display": "block"}).text}
    </div>

    <small style="display:block; font-size:.65em; line-height:1.25">Template: [Brunner, Grillet et al. (2021)](https://doi.org/10.1038/s41596-021-00548-8) · [Macé &amp; Montaldo (2020)](https://doi.org/10.5281/zenodo.4905862). Atlas: [Allen CCFv3](https://doi.org/10.1016/j.cell.2020.04.007) via BrainGlobe.</small>
    """)
    return


@app.cell(hide_code=True)
def _(Path, mo):
    mo.md(f"""
    # Iconeus BPS for rodents

    <span class="acquisition-cut" hidden></span>

    <div style="width:min(100%, 87cqh); margin:.25rem auto">
      {mo.image(Path("assets/navigation-rodent-bps.webp"), alt="Mouse example: align a 3D vessel map to the Allen atlas and move the motorized probe to the target plane", width="100%", style={"display": "block", "margin": "0"}).text}
    </div>

    <small style="display:block; font-size:.65em; line-height:1.25">Mouse example · [Iconeus BPS](https://iconeus.com/products/software-suite/) · Nouhoum et al. (2021), [Fig. 1](https://doi.org/10.1038/s41598-021-94764-7) · CC BY 4.0.</small>
    """)
    return


@app.cell(hide_code=True)
def _(Path, mo):
    def _navigation_view(title, intro, photo, alt, cards, credits):
        _image = mo.image(
            Path("assets") / photo,
            alt=alt,
            width="100%",
            style={"margin": "0", "display": "block"},
        ).text
        _cards = "".join(
            f'<div style="padding:.5rem .65rem; line-height:1.25; border:2px solid #e94b5f; border-radius:12px; background:#111720"><strong>{label}</strong><br>{text}</div>'
            for label, text in cards
        )
        return mo.md(f"""
        # {title}

        <span class="acquisition-cut" hidden></span>

        {intro}

        <div style="display:flex; align-items:center; gap:.8rem; margin:.4rem 0">
          <div style="flex:1.5; min-width:0"><div style="width:min(100%, 88cqh); margin:auto">{_image}</div></div>
          <div style="flex:1; min-width:0; display:grid; gap:.4rem; font-size:.82em">{_cards}</div>
        </div>

        <small style="display:block; font-size:.65em; line-height:1.25">{credits}</small>
        """)

    _navigation_view(
        "Navigating larger brains",
        "**No ready-made vascular navigation workflow.**",
        "navigation-human-tracking.webp",
        "Ultrasound probe path reconstructed from optical tracking of the probe and personalized helmet",
        [
            (
                "Human example",
                "Optical tracking → MRI",
            ),
            (
                "Open toolbox",
                "PLUS · OpenIGTLink · SlicerIGT",
            ),
        ],
        "Soloukey et al. (2025), [Fig. 1B](https://pmc.ncbi.nlm.nih.gov/articles/PMC12175903/) · CC BY 4.0. Open tools: [PLUS](https://plustoolkit.github.io/) · [OpenIGTLink](https://openigtlink.org/) · [SlicerIGT](https://www.slicerigt.org/).",
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Multimodal recordings
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Metadata & synchronization

    <div style="display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1.35fr); gap:.8rem; margin:1rem 0">
      <div style="min-width:0; padding:.8rem 1rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:left">
        <div style="color:#68bded; font-weight:700">01 · Save the metadata</div>
        <div style="display:grid; gap:.45rem; margin-top:.55rem; font-size:.82em; line-height:1.25">
          <div style="padding:.45rem .65rem; border-radius:8px; background:#1a2030"><strong>Context</strong><br>Subject · session · condition</div>
          <div style="padding:.45rem .65rem; border-radius:8px; background:#1a2030"><strong>Geometry</strong><br>Probe · pose · voxel size</div>
          <div style="padding:.45rem .65rem; border-radius:8px; background:#1a2030"><strong>Signal</strong><br>Sequence · data format · frame times</div>
        </div>
      </div>
      <div style="min-width:0; padding:.8rem 1rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:left">
        <div style="color:#f5c2ca; font-weight:700">02 · Align the clocks</div>
        <svg viewBox="0 0 560 210" role="img" aria-label="Three shared timing pulses align the clocks of a Doppler frame stream, an on-off stimulus, and a fluctuating behaviour trace." style="display:block; width:100%; margin:.35rem 0">
          <g fill="#1a2030">
            <rect x="118" y="36" width="420" height="45" rx="8"/>
            <rect x="118" y="86" width="420" height="45" rx="8"/>
            <rect x="118" y="136" width="420" height="45" rx="8"/>
          </g>
          <path d="M156 30v151 M328 30v151 M500 30v151" stroke="#f392a1" stroke-width="1.6" stroke-dasharray="4 4" opacity=".8"/>
          <g fill="#f392a1">
            <circle cx="156" cy="27" r="3.5"/><circle cx="328" cy="27" r="3.5"/><circle cx="500" cy="27" r="3.5"/>
          </g>
          <path d="M130 58H526" stroke="#526176" stroke-width="1.2"/>
          <path d="M137 52v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12" stroke="#68bded" stroke-width="2.4" stroke-linecap="round"/>
          <path d="M130 119h63V97h76v22h91V97h92v22h74" fill="none" stroke="#e6bf77" stroke-width="2.4" stroke-linejoin="round"/>
          <path d="M130 164l8 -4 8 8 8 -6 8 1 8 5 8 -9 8 3 8 -5 8 11 8 -4 8 -12 8 3 8 8 8 -5 8 11 8 -5 8 2 8 -8 8 9 8 -2 8 -14 8 3 8 8 8 -5 8 9 8 -3 8 -7 8 5 8 -5 8 9 8 2 8 -11 8 8 8 -16 8 4 8 11 8 -6 8 10 8 -5 8 2 8 -12 8 10 8 -3 8 8 8 2 8 -8 8 3 8 -8 4 5" fill="none" stroke="#8cd9ac" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
          <g font-size="17" font-weight="600">
            <text x="156" y="17" text-anchor="middle" fill="#f5c2ca">Pulse 1</text><text x="328" y="17" text-anchor="middle" fill="#f5c2ca">Pulse 2</text><text x="500" y="17" text-anchor="middle" fill="#f5c2ca">Pulse 3</text>
            <text x="0" y="64" fill="#68bded">fUSI frames</text><text x="0" y="114" fill="#e6bf77">Stimulus</text><text x="0" y="164" fill="#8cd9ac">Behaviour</text>
          </g>
          <path d="M118 195H535l-6 -4m6 4 -6 4" fill="none" stroke="#9fb7bc" stroke-width="1.4"/>
          <text x="112" y="200" text-anchor="end" fill="#9fb7bc" font-size="15">Time</text>
        </svg>
        <div style="font-size:.82em; line-height:1.3">Log shared pulses to check clock offset and drift.</div>
      </div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Which setup fits your experiment?

    | Route | Expertise | Coverage | Motorized 3D | Flexibility | Cost |
    | :-- | :--: | :--: | :--: | :--: | :--: |
    | **Iconeus One** | 🔧 | 2D · 3D | <span style="color:#75efbd" aria-label="Supported">✓</span> | 🧩 | 💰💰💰💰 |
    | **Vevo F2xc + VADA** | 🔧🔧 | 2D | — | 🧩🧩 | 💰💰💰 |
    | **Verasonics + AUTC** | 🔧🔧🔧 | 2D · 3D | — | 🧩🧩🧩 | 💰💰 |
    | **Verasonics + EffUSIve** | 🔧🔧🔧🔧 | 2D · 3D<sup>&#42;</sup> | — | 🧩🧩🧩🧩 | 💰 |

    <small style="display:block; font-size:.7em; line-height:1.3">&#42; EffUSIve 3D planned Jan. 2027.</small>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="width:4.5rem; height:5px; border-radius:2px; background:var(--primary); margin:0 auto 1rem"></div>
      <div role="heading" aria-level="1" style="font-family:var(--marimo-heading-font); font-size:clamp(2.75rem, 8cqw, 7rem); font-weight:700; line-height:1.1; text-align:center">Standardization</div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(CARD, Path, captioned, figures, fragment, mo, row, swap_stops):
    def _reference(text):
        """Where a picture comes from, in small."""
        return mo.md(f"<small>{text}</small>")


    _commons = "https://commons.wikimedia.org/wiki/File:"
    # The slide opens on a story: a foot for each country, then one metre in the street.
    _history = mo.vstack(
        [
            row(
                [
                    # An empty caption keeps the two pictures on one line.
                    captioned(figures.render_foot_table(), "&nbsp;", "42cqh"),
                    fragment(
                        captioned(
                            Path("assets/metre-rue-de-vaugirard.jpg"),
                            "36 rue de Vaugirard",
                            "42cqh",
                        ),
                        0,
                    ),
                ],
                gap=2,
            ),
            # The motto of the metric system comes with the metre.
            fragment(
                mo.md(
                    "<div style='text-align: center'>"
                    "<em style='font-size: 1.15em'>« À tous les temps, à tous les peuples »</em>"
                    "<span style='color: #9fb7bc'> · For all time, for all people</span></div>"
                ),
                0,
            ),
            # The source of the photograph comes with the photograph. The two links go to
            # the pages of the files, which name the authors and the licences.
            row(
                [
                    _reference(f"Source: [Wikipedia]({_commons}Fußmaße1.jpg)"),
                    fragment(
                        _reference(
                            ", [Wikipedia]"
                            f"({_commons}Standard_metre,_rue_de_Vaugirard,_Paris_2025-09-05.jpg)"
                        ),
                        0,
                    ),
                ],
                "start",
                gap=0,
            ),
        ],
        gap=1,
    )

    # The four words of FAIR: what each one asks for, and a small drawing of it.
    _principles = {
        "Findable": (
            "An identifier that lasts, and rich metadata",
            '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l5 5"/>',
        ),
        "Accessible": (
            "Open to download, with a standard protocol",
            '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V7.5a4 4 0 0 1 7.6-1.7"/>',
        ),
        "Interoperable": (
            "Shared formats and a shared vocabulary",
            '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/>'
            '<path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
        ),
        "Reusable": (
            "A licence, a history, and a community standard",
            '<path d="M4 12a8 8 0 0 1 13.7-5.7L20 8.5"/><path d="M20 4v4.5h-4.5"/>'
            '<path d="M20 12a8 8 0 0 1-13.7 5.7L4 15.5"/><path d="M4 20v-4.5h4.5"/>',
        ),
    }


    def _principle(word):
        """One word of FAIR. Its first letter shows first: its card comes at key press 2."""
        asks, drawing = _principles[word]
        later = 'class="fragment" data-fragment-index="2"'
        drawing = (
            f'<svg {later} viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#68bded" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" '
            f'style="width: 2.6em; height: 2.6em">{drawing}</svg>'
        )
        letter = (
            '<span style="color: #e94b5f; font-size: 2.2em; line-height: 1; '
            f'font-family: var(--marimo-heading-font)">{word[0]}</span>'
        )
        return (
            '<div style="position: relative; padding: 1.2rem 1.3rem 1.4rem; text-align: left">'
            # The frame of the card lies under the text, so that the letter can show before it.
            f'<div {later} style="position: absolute; inset: 0; {CARD}; border-top: 4px solid #e94b5f"></div>'
            '<div style="position: relative; display: flex; justify-content: space-between; '
            'align-items: flex-start">'
            f'<div style="font-size: 1.45em; font-weight: 700">{letter}<span {later}>{word[1:]}</span></div>'
            f"{drawing}</div>"
            f'<div {later} style="position: relative; margin-top: 1rem; line-height: 1.3; color: #c9d6d9">'
            f"{asks}</div></div>"
        )


    _cards = "".join(_principle(word) for word in _principles)
    _cards = mo.Html(
        '<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 1.2rem">'
        f"{_cards}</div>"
    )
    # The second key press swaps the story for the four letters. The third one shows the cards.
    _fair = mo.vstack(
        [
            _cards,
            fragment(
                _reference(
                    "FAIR: M. Wilkinson et al. (2016), "
                    "[Sci. Data 3, 160018](https://doi.org/10.1038/sdata.2016.18)."
                ),
                2,
            ),
        ],
        gap=2,
    )

    mo.vstack(
        [
            mo.md("# Data standardization · Why?"),
            swap_stops([_history, _fair], start=1),
        ],
        gap=1.5,
    )
    return


@app.cell(hide_code=True)
def _(CARD, Path, fragment, mo, row, swap_stops):
    _comic = Path("assets/xkcd-standards.png")
    _credit = mo.md(
        "<small>R. Munroe, xkcd: [Standards](https://xkcd.com/927/) · CC BY-NC 2.5.</small>"
    )


    def _crossed(picture):
        """A picture with a red cross over it."""
        cross = (
            '<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" '
            'style="position: absolute; inset: 0; width: 100%; height: 100%">'
            '<path d="M4 4 96 96M96 4 4 96" stroke="#e94b5f" stroke-width="9" opacity="0.9" '
            'stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
        )
        return mo.Html(
            f'<div style="position: relative; display: inline-block">{picture.text}{cross}</div>'
        )


    # The comic does not apply to us today: fUSI has one proposal.
    _proposal = mo.Html(
        '<div style="text-align: left">'
        '<div style="color: #9fb7bc">First fUSI data standards proposal</div>'
        '<div style="font-family: var(--marimo-heading-font); font-size: 2.6em; font-weight: 700; '
        'line-height: 1.2">fUSI-BIDS</div>'
        '<div style="margin-top: 0.8rem; font-size: 0.8em; line-height: 1.4; color: #9fb7bc">'
        "S. Le Meur-Diebolt, J.-C. Mariani, T. Deffieux<br>"
        "BIDS Extension Proposal 40 · v0.0.14</div></div>"
    )
    _one = mo.vstack(
        [
            row(
                [
                    _crossed(mo.image(_comic, height="36cqh")),
                    _proposal,
                    mo.image(Path("assets/qr-fusi-bids-proposal.png"), height="30cqh", rounded=True),
                ],
                gap=2.5,
            ),
            _credit,
        ],
        gap=1.5,
    )

    # What BIDS does, in the words of R. Gau.
    _does = [
        "modularizes <strong>data</strong>",
        "specifies a <strong>folder structure</strong>",
        "names <strong>files</strong> for humans and machines",
        "uses interoperable <strong>file formats</strong>",
        "documents <strong>metadata</strong>",
        "minimizes <strong>duplication</strong>",
    ]
    _does = "".join(
        f'<div style="{CARD}; padding: 0.4rem 0.9rem"><span style="color: #8cd9ac">✓</span> {line}</div>'
        for line in _does
    )
    _does = mo.Html(
        '<div style="text-align: left; white-space: nowrap">'
        '<div style="font-size: 1.2em; margin-bottom: 0.6rem"><strong>BIDS</strong>'
        '<span style="color: #9fb7bc"> · Brain Imaging Data Structure</span></div>'
        f'<div style="display: grid; gap: 0.45rem; font-size: 0.95em">{_does}</div></div>'
    )

    # The modalities of BIDS and their data types, as on the website of BIDS.
    _modalities = {
        "MRI": ["anat", "func", "dwi", "perf"],
        "PET": ["pet"],
        "meeg": ["eeg", "meg", "ieeg"],
        "behavioral": ["beh"],
        "microscopy": ["micr"],
        "NIRS": ["nirs"],
        "motion": ["motion"],
        "MRS": ["mrs"],
    }


    def _column(modality, datatypes, style="", note=""):
        """One modality of BIDS: its name above the folders of its data types."""
        datatypes = "".join(
            f'<code style="padding: 0.15rem 0.4rem; border-radius: 6px; background: #1a2030">{name}</code>'
            for name in datatypes
        )
        return (
            f'<div style="{CARD}; padding: 0.5rem; display: flex; flex-direction: column; '
            f'gap: 0.45rem; text-align: center; {style}">'
            f"<strong>{modality}</strong>{datatypes}{note}</div>"
        )


    _official = "".join(_column(modality, datatypes) for modality, datatypes in _modalities.items())
    # The last key press adds the column that the proposal asks for.
    _fusi = fragment(
        mo.Html(
            _column(
                "fUSI",
                ["fusi", "susi"],
                "border: 2px dashed #e94b5f",
                '<span style="margin-top: auto; font-size: 0.85em; color: #e94b5f">proposal</span>',
            )
        ),
        2,
        # The column takes the height of the other columns.
        style="display: flex",
    )
    _table = mo.Html(
        '<div style="display: flex; align-items: stretch; gap: 0.4rem; font-size: 0.8em">'
        f"{_official}{_fusi.text}</div>"
    )
    _bids = mo.vstack(
        [
            row([_does, _table], gap=2),
            mo.md(
                "<small>BIDS: K. Gorgolewski et al. (2016), "
                "[Sci. Data 3, 160044](https://doi.org/10.1038/sdata.2016.44) · "
                "six points: R. Gau, [Intro to BIDS](https://www.youtube.com/watch?v=OHxnwzOKqHM) · "
                "table: [BIDS website]"
                "(https://bids.neuroimaging.io/getting_started/folders_and_files/folders.html), "
                "CC BY 4.0.</small>"
            ),
        ],
        gap=1.5,
    )

    mo.vstack(
        [
            mo.md("# Data standardization · fUSI-BIDS"),
            # Each key press swaps the view: the comic, the proposal, what BIDS is.
            swap_stops(
                [mo.vstack([row([mo.image(_comic, height="45cqh")]), _credit], gap=1.5), _one, _bids]
            ),
        ],
        gap=1.5,
    )
    return


@app.cell(hide_code=True)
def _(CARD, Path, file_listing, fragment, mo, row):
    # The levels of the folders of a BIDS dataset, from the outside to the data.
    _levels = '<span style="color: #9fb7bc">›</span>'.join(
        f'<span style="{CARD}; padding: 0.35rem 0.9rem">{level}</span>'
        for level in ("Project", "Subject", "Session", "Datatype", "Data")
    )
    _levels = mo.Html(
        '<div style="display: flex; justify-content: center; align-items: center; gap: 0.7rem; '
        f'font-size: 1.15em">{_levels}</div>'
    )

    # The two files of one acquisition: the end of the name, its color, what it holds.
    _files = {
        "pwd.nii.gz": ("#e94b5f", "Power Doppler volumes and their place in space"),
        "pwd.json": ("#ffd43b", "Probe, sequence, clutter filter, timing"),
    }


    def _name(ending):
        """The name of one file of the acquisition, with its end in color."""
        color = _files[ending][0]
        return f'sub-03_ses-01_task-whiskers_<span style="color: {color}">{ending}</span>'


    # An invented dataset that follows the template of the proposal (section 3.4.1).
    _tree = file_listing(
        "my-study/\n"
        "├── dataset_description.json\n"
        "├── participants.tsv\n"
        "└── sub-03/\n"
        "    └── ses-01/\n"
        "        └── fusi/\n"
        f"            ├── {_name('pwd.nii.gz')}\n"
        f"            └── {_name('pwd.json')}"
    )


    def _card(ending):
        """What one file holds, in the color of its name in the tree."""
        color, holds = _files[ending]
        style = f"{CARD}; border-left: 4px solid {color}; padding: 0.5rem 1rem"
        name = f'<code style="color: {color}">_{ending}</code>'
        return mo.Html(f'<div style="{style}">{name}<br>{holds}</div>')


    # The first key press shows a dataset with these levels.
    _dataset = fragment(
        row(
            [_tree, mo.vstack([_card(ending) for ending in _files], align="stretch", gap=0.8)],
            gap=2.5,
        ),
        0,
    )
    # The last key press invites the room to the Discord of fUSI-BIDS.
    _invitation = fragment(
        row(
            [
                mo.image(Path("assets/qr-fusi-bids-discord.png"), height="20cqh", rounded=True),
                mo.md(
                    "<div style='text-align: left; font-size: 1.15em'>"
                    "<strong>Come talk to us</strong> on how to BIDSify your dataset.</div>"
                ),
            ],
            gap=1.5,
        ),
        1,
    )

    mo.vstack(
        [mo.md("# Data standardization · fUSI in BIDS"), _levels, _dataset, _invitation],
        gap=1.5,
    )
    return


@app.cell(hide_code=True)
def _(figures, fragment, mo, row):
    def _share(step, share, whose):
        """A share of the researchers of the survey, in big, above what they failed to do."""
        share = f"<div style='font-size: 2.6em; font-weight: 700; color: #e94b5f'>&gt; {share}%</div>"
        what = f"<div style='line-height: 1.3'>failed to reproduce<br>{whose} experiment</div>"
        return fragment(mo.md(share + what), step)


    mo.vstack(
        [
            mo.md("# Code standardization · Why?"),
            row(
                [
                    mo.image(figures.render_reproducibility_survey(), height="60cqh"),
                    mo.vstack(
                        [_share(0, 70, "another scientist's"), _share(1, 50, "their own")],
                        gap=2,
                    ),
                ],
                gap=1,
            ),
            mo.md(
                "<small>Numbers from M. Baker (2016), [Nature 533, 452–454]"
                "(https://doi.org/10.1038/533452a): a survey of 1,576 researchers.</small>"
            ),
        ],
        gap=0.5,
    )
    return


@app.cell(hide_code=True)
def _(CARD, captioned, figures, fragment, mo, quote, row):
    def _card(step, what, how):
        """One thing to share, and the tool or the place for it."""
        style = f"{CARD}; padding: 0.6rem 1.2rem; font-size: 1.15em"
        return fragment(mo.Html(f'<div style="{style}"><strong>{what}</strong><br>{how}</div>'), step)


    # The query, as text for the slide: the slide says "title or abstract" in words, and
    # markdown must not read the star.
    _query = figures.FUSI_PAPERS_QUERY.replace("[tiab]", "").replace("*", "&#42;")

    mo.vstack(
        [
            mo.md("# Standardization · As a community"),
            row(
                [
                    captioned(
                        figures.render_fusi_publications(),
                        "Papers on fUSI of the brain in PubMed",
                        "52cqh",
                    ),
                    mo.vstack(
                        [
                            _card(0, "Share data", "fUSI-BIDS"),
                            _card(1, "Share code", "ConfUSIus"),
                            _card(2, "Share methods", "Workshops like this one"),
                        ],
                        align="stretch",
                        gap=1,
                    ),
                ],
                gap=4,
            ),
            mo.md(
                f"<small>[PubMed](https://pubmed.ncbi.nlm.nih.gov/?term={quote(figures.FUSI_PAPERS_QUERY)})"
                f", 30 Nov 2026, title or abstract: {_query}</small>"
            ),
        ],
        gap=1.5,
    )
    return


@app.cell(hide_code=True)
def _(mo):
    # A live page: this slide needs the network.
    mo.vstack(
        [
            mo.md("# ConfUSIus dataset collection"),
            mo.Html(
                '<iframe src="https://confusius-datasets.s3.amazonaws.com/index.html" '
                'title="ConfUSIus dataset collection" '
                # The height follows the width, so it follows the slide and not the
                # window: the page never makes the slide scroll.
                'style="width: 100%; aspect-ratio: 2.7; border: 0; border-radius: 8px; '
                'background: white"></iframe>'
            ),
        ],
        gap=1,
    )
    return


@app.cell
def _(cf):
    from bids import BIDSLayout

    # Fetch recordings and associated data of rat 75 and rat 83.
    bids_root = cf.datasets.fetch_cybis_pereira_2026(
        datasets=["rawdata", "dlc-videos"], subjects=["rat75", "rat83"],
    )

    # fUSI-BIDS is not in the BIDS validator yet: do not validate the file names.
    layout = BIDSLayout(bids_root, derivatives=bids_root / "derivatives/dlc-videos", validate=False)
    # layout.get(subject="rat75", session="20220524", extension=".nii.gz")
    layout.get(return_type="id", target="UltrafastSamplingFrequency")
    # layout.get(UltrafastSamplingFrequency=500.0)
    return BIDSLayout, layout


@app.cell
def _(layout):
    import pandas as pd

    # All the files of one recording: raw data and derivatives.
    recording = {"subject": "rat75", "session": "20220523", "acquisition": "slice32"}
    motion_file = layout.get(**recording, suffix="motion", extension=".tsv")[0]

    pd.read_csv(motion_file, sep=r"\t").head().round(3)
    return (recording,)


@app.cell
def _(cf, layout, mo, recording):
    import cv2

    # The same entities find the recording, and the video of the tracking in the derivatives.
    pwd = cf.load(layout.get(**recording, task="openfield", suffix="pwd", extension=".nii.gz")[0])
    video_file = layout.get(**recording, suffix="video", extension=".mp4")[0]
    video = cv2.VideoCapture(video_file.path)
    video.set(cv2.CAP_PROP_POS_FRAMES, 3000)  # 60 s after the start, at 50 frames per second
    # The first volume of the recording, next to one picture of the video.
    first_volume = pwd.isel(time=0).fusi.scale.db().fusi.plot.volume().figure
    mo.hstack([first_volume, mo.image(video.read()[1][..., ::-1], height=300)], justify="center")
    return (pwd,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="width:4.5rem; height:5px; border-radius:2px; background:var(--primary); margin:0 auto 1rem"></div>
      <div role="heading" aria-level="1" style="font-family:var(--marimo-heading-font); font-size:clamp(2.75rem, 8cqw, 7rem); font-weight:700; line-height:1.1; text-align:center">Registration</div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(figures, mo):
    space_definition_pngs = mo.persistent_cache(figures.render_space_definitions)()

    _meanings = {
        "Voxel space": "Index of the voxel",
        "World space": "For a given acquisition<br>e.g. probe space",
        "Reference space": "To be shared across acquisitions<br>e.g. templates, atlases",
    }

    def _line(name, meaning):
        """One space: its name and meaning, then ten voxels with their positions in it."""
        meaning = f"<span style='font-size: 0.75em; opacity: 0.6'>{meaning}</span>"
        picture = mo.image(space_definition_pngs[name], height="18cqh")
        text = mo.md(f"- **{name}**<br>{meaning}")
        return f"<div>{text.text}</div><div>{picture.text}</div>"

    _lines = "".join(_line(name, meaning) for name, meaning in _meanings.items())

    mo.vstack(
        [
            mo.md("# Coordinate spaces"),
            mo.Html(
                "<div style='display: grid; grid-template-columns: auto 1fr; "
                f"align-items: center; gap: 0 2rem'>{_lines}</div>"
            ),
        ],
        gap=1,
    )
    return


@app.cell(hide_code=True)
def _(Path, cf, eiffel, mo, swap_stops):
    # A synthetic power Doppler dataset: a wireframe Eiffel tower, scanned six times.
    # The first scan is the reference. Each other scan has one change: tune the values
    # here and the slides follow.
    TOWER_CHANGES = {
        "reference": ("none", 0),
        "translated": ("shift", 1.0),  # mm to the right
        "rotated": ("rotation", 10),  # lean to the right about the foot, degrees
        "sheared": ("shear", 0.18),  # mm to the right, per mm of height
        "bent": ("bend", 0.8),  # mm to the right, near the middle of the tower
        "other": ("other", (0.85, 7)),  # another tower: (size, lean in degrees)
    }

    _simulate = mo.persistent_cache(eiffel.simulate_tower)
    # Save each scan as NIfTI, then load it like any other power Doppler file.
    towers = {}
    for _seed, (_name, (_change, _amount)) in enumerate(TOWER_CHANGES.items()):
        _path = Path("data/eiffel") / f"sub-eiffel_ses-{_name}_pwd.nii"
        _path.parent.mkdir(parents=True, exist_ok=True)
        cf.save(
            cf.create_voxeldata(
                _simulate(_change, _amount, _seed),
                dims=("k", "j", "i"),
                spacing=eiffel.TOWER_SPACING,
                attrs={
                    "Description": "Simulated power Doppler of a wireframe Eiffel tower."
                },
            ),
            _path,
        )
        towers[_name] = cf.load(_path).compute()

    # The slides show and register one picture of each scan: its projection along z.
    tower_mips = {name: eiffel.project_tower(tower) for name, tower in towers.items()}

    tower_space_pngs = mo.persistent_cache(eiffel.render_tower_spaces)(
        tower_mips["reference"]
    )

    def _stop(step):
        """The picture and the text for one stop, from voxel space to world space."""
        trail = " → ".join(
            f"**{name}**"
            if index == step
            else f"<span style='opacity: 0.45'>{name}</span>"
            for index, name in enumerate(["Voxel space", "World space"])
        )
        equation = [
            r"$$(i, j, k) = I(i, j, k)$$",
            r"$$(x_0, y_0, z_0) = (S \circ I)(i, j, k)$$",
        ][step]
        caption = ["Positions are voxel indices.", "Positions are in millimetres."][
            step
        ]
        text = [
            mo.md(
                f"<span style='white-space: nowrap; font-size: 0.8em'>{trail}</span>"
            ),
            mo.md(equation),
            mo.md(caption),
        ]
        return mo.hstack(
            [
                mo.image(tower_space_pngs[step], height="60cqh"),
                mo.vstack(text, gap=1.5),
            ],
            justify="center",
            gap=4,
            align="center",
        )

    mo.vstack(
        [mo.md("# Voxel to world space"), swap_stops([_stop(0), _stop(1)])],
        gap=1,
    )
    return (tower_mips,)


@app.cell(hide_code=True)
def _(FIXED, MOVING, eiffel, fragment, mo, tower_mips):
    _film = mo.persistent_cache(eiffel.film_tower_registration)

    # ponytail: one resolution is enough for these small changes on a coarse picture. If
    # a larger change stops the search too early, add `use_multi_resolution=True`.
    _linear = dict(learning_rate=1.0, number_of_iterations=300)
    _settings = {
        "translated": dict(transform_type="translation", **_linear),
        "rotated": dict(transform_type="rigid", **_linear),
        "sheared": dict(transform_type="affine", **_linear),
        # The mesh is (k, j, i): one cell across the plane. Keep the automatic step size
        # here: with a fixed `learning_rate`, this search diverges.
        "bent": dict(
            transform_type="bspline", mesh_size=(1, 8, 2), number_of_iterations=60
        ),
    }
    tower_registrations = {
        name: _film(tower_mips["reference"], tower_mips[name], **settings)
        for name, settings in _settings.items()
    }

    _before = tower_registrations["translated"][0]


    def _colored(text, color):
        return f"<span style='color: {color}'>{text}</span>"


    def _world_space(color):
        """The world space of one volume, with its S in the color of the volume."""
        return mo.md(rf"$$(x_0, y_0, z_0) = \textcolor{{{color}}}{{S}}(i, j, k)$$")


    # The two volumes have the same voxel grid and the same S. Key press 1 asks the
    # question. Key press 2 shows the transform.
    mo.hstack(
        [
            mo.image(_before, height="66cqh"),
            mo.vstack(
                [
                    mo.md(_colored("Reference volume", FIXED)),
                    _world_space(FIXED),
                    mo.md(_colored("Second volume", MOVING)),
                    _world_space(MOVING),
                    fragment(
                        mo.md(
                            rf"How to modify $\textcolor{{{MOVING}}}{{S}}$ so that the "
                            f"{_colored('second', MOVING)} and {_colored('first', FIXED)} "
                            "volumes are aligned in the world space?"
                        ),
                        0,
                    ),
                    fragment(
                        mo.md(
                            r"$$(x_1, y_1, z_1) = "
                            rf"(T \circ \textcolor{{{MOVING}}}{{S}})(i, j, k)$$"
                        ),
                        1,
                    ),
                ],
                gap=1,
            ),
        ],
        justify="center",
        gap=4,
        align="center",
    )
    return (tower_registrations,)


@app.cell(hide_code=True)
def _(eiffel, mo, tower_mips, tower_registrations):
    _warp = mo.persistent_cache(eiffel.render_tower_warp)
    tower_warp_png = _warp(tower_mips["bent"], tower_registrations["bent"][2])

    def _card(tower, name, *lines, warp=None):
        """One kind of transform: its film, beside its name and a few short lines.

        `warp` is one more picture, for the right of the film.
        """
        pictures = [tower_registrations[tower][1]] + [warp] * (warp is not None)
        text = mo.vstack([mo.md(f"**{name}**"), *map(mo.md, lines)], gap=0.5)
        return mo.callout(
            mo.hstack(
                [*(mo.image(picture, height="26cqh") for picture in pictures), text],
                justify="start",
                gap=1.5,
                align="center",
            )
        )

    _cards = [
        _card("translated", "Translation transform", "$N$ parameters"),
        _card(
            "rotated",
            "Rigid transform",
            "Translation + rotation",
            "$N + N(N-1)/2$ parameters",
        ),
        _card(
            "sheared",
            "Affine transform",
            "Rigid + zooms + shear",
            "$N + N^2$ parameters",
        ),
        _card(
            "bent",
            "Deformation fields",
            "$N$ per control point (B-spline),<br>"
            "up to $N$ per voxel (dense field, e.g. SyN)",
            # The arrows show the motion that the B-spline found for the moving tower.
            warp=tower_warp_png,
        ),
    ]

    mo.vstack(
        [
            mo.md("# Transforms"),
            mo.md("$N$ = spatial dimensions").style({"opacity": "0.6"}),
            mo.hstack(_cards[:2], widths="equal", align="stretch", gap=1),
            mo.hstack(_cards[2:], widths="equal", align="stretch", gap=1),
        ],
        gap=1,
    )
    return


@app.cell(hide_code=True)
def _(Path, captioned, cf, eiffel, fragment, mo, row, tower_mips):
    # Save the atlas, then load it like any other ConfUSIus atlas.
    _path = Path("data/eiffel/tpl-eiffel_atlas.zarr")
    cf.io.save_atlas(eiffel.build_tower_atlas(), _path, mode="w")
    tower_atlas = cf.io.load_atlas(_path).compute()
    # The slides use its projection along z, like the scans.
    tower_atlas_mip = tower_atlas.map(eiffel.project_tower, keep_attrs=True)

    tower_atlas_png = mo.persistent_cache(eiffel.render_tower_atlas)(
        tower_atlas_mip.atlas.template, tower_atlas_mip.atlas.annotation
    )

    # The towers do not overlap at the start: their spaces have different origins. The
    # search starts with their centers of mass aligned.
    tower_template_registration = mo.persistent_cache(
        eiffel.film_template_registration
    )(
        tower_atlas_mip.atlas.template,
        tower_atlas_mip.atlas.annotation,
        tower_mips["other"],
        transform_type="affine",
        initialization="center_moments",
        learning_rate=1.0,
        number_of_iterations=300,
    )

    _film, _in_template, _in_world, _ = tower_template_registration
    # The names of the regions, from the top of the tower down, in their colors.
    _names = "<br>".join(
        f"<span style='color: {color}'>{name}</span>"
        for name, color in reversed(eiffel.TOWER_REGIONS.values())
    )

    def _result(picture, caption):
        """One result of the registration: a small picture, beside its caption."""
        caption = (
            f"<span style='font-size: 0.8em; white-space: nowrap'>{caption}</span>"
        )
        return row([mo.image(picture, height="27cqh"), mo.md(caption)], "start", gap=1)

    # The slide starts with the template and its atlas. Key press 1 shows the registration
    # of a volume to the template. Key press 2 shows the two results.
    mo.vstack(
        [
            mo.md("# Templates and atlases"),
            row(
                [
                    row(
                        [mo.image(tower_atlas_png, height="60cqh"), mo.md(_names)],
                        gap=1,
                    ),
                    fragment(
                        captioned(_film, "World space → Template space", "54cqh"), 0
                    ),
                    fragment(
                        mo.vstack(
                            [
                                _result(_in_template, "World space → Template space"),
                                _result(_in_world, "Atlas → World space"),
                            ],
                            gap=1,
                        ),
                        1,
                    ),
                ],
                gap=2.5,
            ),
        ],
        gap=1,
    )
    return tower_atlas_mip, tower_template_registration


@app.cell(hide_code=True)
def _(
    Path,
    captioned,
    eiffel,
    fragment,
    mo,
    np,
    row,
    swap_stops,
    tower_atlas_mip,
    tower_mips,
    tower_template_registration,
):
    _names = eiffel.TOWER_SIDES
    _template, _volume = tower_atlas_mip.atlas.template, tower_mips["other"]
    _sides = tower_atlas_mip.atlas.hemispheres.where(
        tower_atlas_mip.atlas.annotation > 0, 0
    )
    # ConfUSIus brings the atlas into the world space of the volume. The grid is finer
    # than the volume in the plane of the picture, for a clean line between the two sides.
    _finer = {"k": 1, "j": 2, "i": 4}
    _spacing = {dim: _volume.fusi.spacing[dim] / _finer[dim] for dim in "kji"}
    _in_world = tower_atlas_mip.atlas.resample(
        np.linalg.inv(tower_template_registration[3]),
        output_sizes={dim: _volume.sizes[dim] * _finer[dim] for dim in "kji"},
        output_spacing=_spacing,
        output_origin={
            axis: _volume.fusi.origin[axis]
            + (_spacing[dim] - _volume.fusi.spacing[dim]) / 2
            for axis, dim in zip("zyx", "kji")
        },
        output_direction=_volume.fusi.direction,
    )
    tower_side_pngs = {
        "template": eiffel.picture_tower_sides(_template, _sides.values[0], _names),
        "views": eiffel.draw_tower_views(),
        # Our volume shows the other face of the tower: its west is where the atlas has
        # its east. The registration cannot see it, because the tower is symmetric.
        "volume": eiffel.picture_tower_sides(
            _volume,
            _in_world.hemispheres.where(_in_world.annotation > 0, 0).values[0],
            {1: _names[2], 2: _names[1]},
        ),
    }

    # The template shows one face of the tower, and our volume shows the other face. Key
    # press 1 shows the two views, and key press 2 shows our volume. Key press 3 shows the
    # text. Key press 4 swaps the towers for the same question in a fUSI experiment,
    # with the reference of its figure.
    _towers = row(
        [
            captioned(tower_side_pngs["template"], "Template"),
            fragment(captioned(tower_side_pngs["views"], "&nbsp;"), 0),
            fragment(captioned(tower_side_pngs["volume"], "Our volume"), 1),
        ],
        gap=4,
    )
    _experiment = row(
        [mo.image(Path("assets/orientation-qform-sform.png"), height="55cqh")]
    )

    mo.vstack(
        [
            mo.md("# Image orientation"),
            swap_stops([_towers, _experiment], start=3),
            fragment(
                mo.md(
                    "The orientation of the data and the definition of the spaces matter."
                ),
                2,
            ),
            fragment(
                mo.md(
                    "<small>S. Le Meur-Diebolt, J.-C. Mariani, and T. Deffieux (2026), "
                    "v0.0.13, [Fig. 3](https://zenodo.org/records/22087776) · "
                    "CC BY 4.0.</small>"
                ),
                3,
            ),
        ],
        gap=1,
    )
    return


@app.cell(hide_code=True)
def _(figures, fragment, mo, row):
    motion_animation = mo.persistent_cache(figures.render_motion_correction)()
    sessions_film = mo.persistent_cache(figures.film_session_registration)()
    atlas_png = mo.persistent_cache(figures.render_atlas_overlay)()

    # One image box size for the three columns, whatever the figure proportions. Its
    # height follows the height of the slide, so the slide fits in any window.
    _box = {"width": "100%", "height": "30cqh", "object-fit": "contain"}


    def _part(index, title, png, text):
        """One column, shown at key press `index`."""
        column = mo.callout(
            mo.vstack([mo.md(f"## {title}"), mo.image(png, style=_box), mo.md(text)])
        )
        return fragment(column, index)


    def _reference(text):
        """Where the data of the columns come from, in small text."""
        return mo.md(f"<small>{text}</small>")


    mo.vstack(
        [
            mo.md("# Registration in a fUSI project"),
            mo.hstack(
                [
                    _part(
                        0,
                        "Motion correction",
                        motion_animation,
                        "Each volume time point is registered to a reference volume.",
                    ),
                    _part(
                        1,
                        "Across sessions and animals",
                        sessions_film,
                        "The same coordinates must show the same brain region.",
                    ),
                    _part(
                        2,
                        "Registration to templates",
                        atlas_png,
                        "Atlas registration through pre-aligned power Doppler templates",
                    ),
                ],
                widths="equal",
                align="stretch",
                gap=1.5,
            ),
            # Like the denoising slides, the tools are under the columns. They show with
            # the first column.
            fragment(
                mo.md(
                    '<div style="color: #9fb7bc; font-size: 0.86em">'
                    '<strong style="color: #f5c2ca">Tools:</strong> ConfUSIus · SimpleITK '
                    "· ITK · ANTs · IcoStudio (except motion correction and local "
                    "deformation)</div>"
                ),
                0,
            ),
            # The reference of the data shows with the first column. The second column
            # has the same one. The third column adds its own on the same line.
            row(
                [
                    fragment(
                        _reference("Data from: Cybis Pereira et al. (2026) · CC BY 4.0"), 0
                    ),
                    fragment(_reference("; Nunez-Elizalde et al. (2022) · CC BY 4.0"), 2),
                ],
                "start",
                gap=0,
            ),
        ],
        gap=1.5,
    )
    return


@app.cell
def _(cf, pwd):
    # 24 seconds where the rat moves. Each volume is registered to the first one.
    excerpt = pwd.isel(time=slice(220, 280)).compute()
    corrected = cf.registration.register_volumewise(
        excerpt, transform="affine", moving_intensity_scaling="sqrt", learning_rate=1.0
    )
    # viewer, _ = excerpt.fusi.scale.db().fusi.plot(name="Original")
    # viewer, _ = corrected.fusi.scale.db().fusi.plot(viewer=viewer, name="Motion corrected")
    # The motion that was found for each volume, and how well each registration ended.
    motion = corrected.attrs["motion_params"]
    motion.head().round(3)
    return corrected, excerpt, motion


@app.cell
def _(cf, motion, plt):
    # Four panels in one figure: smaller axis labels than in the other figures of the deck.
    with plt.rc_context({"axes.labelsize": 10}):
        motion_figure, _ = cf.plotting.plot_motion_diagnostics(motion, figsize=(11, 6))
    motion_figure
    return


@app.cell
def _(corrected, excerpt, plt):
    # The voxel that changed the most. Next to a large vessel, motion looks like activity.
    voxel = excerpt.std("time").argmax(dim=["k", "j", "i"])
    _, trace = plt.subplots(figsize=(11, 5))
    excerpt.isel(voxel).plot(ax=trace, label="Before")
    corrected.isel(voxel).plot(ax=trace, label="After")
    trace.legend()
    trace
    return


@app.cell
def _(BIDSLayout, cf):
    # The same slice of the same rat on two consecutive days: one angiography for each day.
    days = ["20220523", "20220524"]
    angio_root = cf.datasets.fetch_cybis_pereira_2026(
        datasets="rawdata", subjects="rat75", sessions=days, acqs="slice32", datatypes="susi"
    )
    # A new layout sees the files of the second day. One query finds the two angiographies.
    angio_files = BIDSLayout(angio_root, validate=False).get(
        session=days, acquisition="slice32", reconstruction="minframe2d", extension=".nii.gz"
    )
    [file.filename for file in angio_files]
    return (angio_files,)


@app.cell
def _(angio_files, cf):
    angios = [cf.load(file.path).fusi.scale.db().compute() for file in angio_files]
    # These files have two world spaces. The qform is the space of the probe, in millimetres.
    day_1, day_2 = [angio.fusi.affine.apply(angio.affines["world_to_qform"]) for angio in angios]
    # Red is the first day and cyan the second day. Where they agree, the picture is white.
    cf.plotting.plot_composite(day_1, day_2).figure
    return day_1, day_2


@app.cell
def _(cf, day_1, day_2):
    # A rigid transform: one rotation and one translation. Try "translation" or "affine".
    registered, transform, diagnostics = cf.registration.register_volume(
        moving=day_2, fixed=day_1, transform_type="rigid", show_progress=True
    )
    return


@app.cell
def _(cf, np):
    # A power Doppler template of the mouse brain, and one mouse of the dataset that made it.
    template = cf.datasets.fetch_template_pepe_mariani_2026().compute()
    mouse_root = cf.datasets.fetch_pepe_mariani_2026(
        datasets="rawdata", subjects="cp230328a", sessions="1CPTses1", datatypes="susi"
    )
    mouse = cf.load(
        mouse_root / "sub-cp230328a/ses-1CPTses1/susi"
        / "sub-cp230328a_ses-1CPTses1_acq-3dscan_probe-linear_pwd.nii.gz"
    ).compute()
    # The y and z axes of this volume point the other way: turn it half a turn around x.
    mouse = mouse.fusi.affine.apply(np.diag([-1.0, -1.0, 1.0, 1.0]))
    template.fusi.scale.db().fusi.plot.volume(slice_coords=[4.0, 5.5, 7.0, 8.5], nrows=1).figure
    return mouse, template


@app.cell
def _(cf, mouse, template):
    # An affine transform can also scale. The square root makes the large vessels count less.
    in_template, template_to_mouse, _ = cf.registration.register_volume(
        moving=mouse,
        fixed=template,
        transform_type="affine",
        moving_intensity_scaling="sqrt",
        fixed_intensity_scaling="sqrt",
    )
    cf.plotting.plot_composite(
        template, in_template, slice_coords=[4.0, 5.5, 7.0, 8.5], nrows=1, normalize_strategy="per_slice"
    ).figure
    return (template_to_mouse,)


@app.cell
def _(cf, mouse, np, template, template_to_mouse):
    # The template knows its transform to the Allen space: chain it with ours.
    mouse_to_allen = template.attrs["affines"]["world_to_sform"] @ np.linalg.inv(template_to_mouse)
    atlas = cf.datasets.fetch_brainglobe_atlas("allen_mouse_100um")
    regions = atlas.atlas.resample_like(mouse, mouse_to_allen)
    slices = [2.0, 3.5, 5.0, 6.5]
    plotter = mouse.fusi.scale.db().fusi.plot.volume(
        slice_coords=slices, nrows=1, cmap="gray", show_colorbar=False
    )
    plotter.add_contours(regions.annotation, slice_coords=slices).figure
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="width:4.5rem; height:5px; border-radius:2px; background:var(--primary); margin:0 auto 1rem"></div>
      <div role="heading" aria-level="1" style="font-family:var(--marimo-heading-font); font-size:clamp(2.75rem, 8cqw, 7rem); font-weight:700; line-height:1.1; text-align:center">Denoising</div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # The denoising workflow

    <div style="display:flex; gap:.6rem; margin:1.2rem 0">
      <div style="flex:1; min-width:0; padding:.85rem; border:2px solid #e94b5f; border-radius:12px; background:#111720">
        <strong>① Clutter filter</strong><br><span style="color:#9fb7bc; font-size:.82em">IQ → Power Doppler</span>
      </div>
      <div style="align-self:center; color:#f5c2ca">→</div>
      <div style="flex:1; min-width:0; padding:.85rem; border:2px solid #e94b5f; border-radius:12px; background:#111720">
        <strong>② Scrubbing</strong><br><span style="color:#9fb7bc; font-size:.82em">Censor bursts</span>
      </div>
      <div style="align-self:center; color:#f5c2ca">→</div>
      <div style="flex:1; min-width:0; padding:.85rem; border:2px solid #e94b5f; border-radius:12px; background:#111720">
        <strong>③ Frequency filter</strong><br><span style="color:#9fb7bc; font-size:.82em">Drift &amp; physiology</span>
      </div>
      <div style="align-self:center; color:#f5c2ca">→</div>
      <div style="flex:1; min-width:0; padding:.85rem; border:2px solid #e94b5f; border-radius:12px; background:#111720">
        <strong>④ Regression</strong><br><span style="color:#9fb7bc; font-size:.82em">Residual confounds</span>
      </div>
    </div>

    <div style="display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:.8rem">
      <div style="padding:.85rem; border:1px solid #2b3548; border-radius:12px; background:#111720"><strong>Noise sources</strong><br>Tissue motion · acoustic flashes · heart / breathing · slow drift</div>
      <div style="padding:.85rem; border:1px solid #2b3548; border-radius:12px; background:#111720"><strong>Order matters</strong><br>Handle spikes first · filter confounds like signal <em>(Lindquist 2019)</em></div>
      <div style="padding:.85rem; border:1px solid #2b3548; border-radius:12px; background:#111720"><strong>Context &amp; QC</strong><br>Task vs. rsFC · awake vs. anaesthetised · QC before &amp; after</div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Clutter filtering

    Raw IQ → Power Doppler: separate **blood flow** from **tissue echoes**.

    | Approach | Mechanism | Trade-off |
    | :-- | :-- | :-- |
    | **Butterworth (high-pass)** | Doppler velocity | Useless alone in awake fUSI — combine with SVD |
    | **Static SVD** | Spatiotemporal coherence, fixed rank | Simple; one cutoff for all frames |
    | **Adaptive SVD** | Per-packet cutoff (e.g. constant-energy) + mask | Best motion robustness — no perfect heuristic yet |

    <div style="margin-top:.9rem; color:#9fb7bc; font-size:.88em">
      <strong style="color:#f5c2ca">Tools:</strong> IcoStudio / IcoLab · AUTC · EffUSIve · PyfUS &nbsp;<em>(requires raw IQ or scanner support)</em>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(fig_png, mo, np, plt):
    _rng = np.random.default_rng(7)
    _fs = 2.5
    _t = np.arange(0, 120, 1 / _fs)
    _drift = 0.9 * np.sin(2 * np.pi * 0.004 * _t)
    _neuro = sum(
        _rng.uniform(0.3, 0.7)
        * np.sin(2 * np.pi * _f * _t + _rng.uniform(0, 2 * np.pi))
        for _f in (0.025, 0.045, 0.07)
    )
    _physio = 1.4 * np.sin(2 * np.pi * 0.65 * _t) + 1.1 * np.sin(2 * np.pi * 1.1 * _t)
    _sig = _drift + _neuro + _physio + _rng.normal(0, 0.25, len(_t))
    _freqs = np.fft.rfftfreq(len(_sig), d=1 / _fs)
    _mag = np.abs(np.fft.rfft(_sig))

    _fig, _ax = plt.subplots(figsize=(5.6, 3.4))
    _ax.set_facecolor("none")
    _ax.plot(_freqs, _mag, color="#3ad9a4", lw=1.8)
    _ax.axvspan(0, 0.01, color="#e94b5f", alpha=0.45, label="Drift (<0.01 Hz)")
    _ax.axvspan(0.1, _fs / 2, color="#f0b429", alpha=0.16, label="High-freq (>0.1 Hz)")
    _ax.axvline(0.01, color="#e94b5f", ls="--", lw=1.2)
    _ax.axvline(0.1, color="#f0b429", ls="--", lw=1.2)
    _ax.set_xlim(0, _fs / 2)
    _ax.set_ylim(0, _mag.max() * 1.12)
    _ax.set_xlabel("Frequency (Hz)", color="#c9d1d9")
    _ax.set_ylabel("Magnitude", color="#c9d1d9")
    _ax.tick_params(colors="#9fb7bc")
    for _s in ("bottom", "left"):
        _ax.spines[_s].set_color("#4b5563")
    _ax.spines[["top", "right"]].set_visible(False)
    _ax.legend(frameon=False, fontsize=11, loc="upper right", labelcolor="#f8f9fb")
    _fig.tight_layout()
    _spec_png = fig_png(_fig)

    mo.md(f"""
    # Frequency filtering

    <div style="display:flex; align-items:center; gap:1.3rem; margin:.8rem 0">
      <div style="flex:1.15; min-width:0">{mo.image(_spec_png, width="100%", style={"margin": "0", "display": "block"}).text}</div>
      <div style="flex:1; min-width:0; display:flex; flex-direction:column; gap:.65rem">
        <div style="padding:.75rem .9rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>High-pass (~0.01 Hz)</strong><br>Cuts slow drifts; keeps broadband signal.
        </div>
        <div style="padding:.75rem .9rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Band-pass (0.01–0.1 Hz)</strong><br>Cuts physiology; low-pass can smear motion spikes.
        </div>
        <div style="padding:.75rem .9rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Watch out</strong><br>Zero-phase · keep task frequencies · mind aliasing.
        </div>
      </div>
    </div>

    <div style="color:#9fb7bc; font-size:.86em">
      <strong style="color:#f5c2ca">Tools:</strong> ConfUSIus · Nilearn · SciPy · IcoStudio / IcoLab
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(fig_png, mo, np, plt):
    _rng = np.random.default_rng(12)
    _t = np.linspace(0, 120, 300)
    _clean = (
        3.2 * np.sin(2 * np.pi * 0.035 * _t)
        + 1.8 * np.cos(2 * np.pi * 0.06 * _t)
        + _rng.normal(0, 0.9, len(_t))
    )
    _confound = (
        18.0 * np.exp(-0.5 * ((_t - 34) / 2.2) ** 2)
        + 24.0 * np.exp(-0.5 * ((_t - 82) / 2.8) ** 2)
        + 4.5 * np.sin(2 * np.pi * 0.008 * _t)
    )
    _raw = _clean + _confound

    _fig, _ax = plt.subplots(figsize=(5.6, 3.4))
    _ax.set_facecolor("none")
    _ax.plot(_t, _raw, color="#e94b5f", lw=1.6, alpha=0.9, label="Before regression")
    _ax.plot(_t, _clean, color="#3ad9a4", lw=1.8, label="After regression")
    _ax.fill_between(
        _t, _clean, _raw, color="#e94b5f", alpha=0.18, label="Removed confounds"
    )
    _ax.set_xlim(0, 120)
    _ax.set_xlabel("Time (s)", color="#c9d1d9")
    _ax.set_ylabel("Signal (a.u.)", color="#c9d1d9")
    _ax.tick_params(colors="#9fb7bc")
    for _s in ("bottom", "left"):
        _ax.spines[_s].set_color("#4b5563")
    _ax.spines[["top", "right"]].set_visible(False)
    _ax.legend(frameon=False, fontsize=11, loc="upper left", labelcolor="#f8f9fb")
    _fig.tight_layout()
    _reg_png = fig_png(_fig)

    mo.md(f"""
    # Confound regression

    <div style="display:flex; align-items:center; gap:1.3rem; margin:.8rem 0">
      <div style="flex:1.15; min-width:0">{mo.image(_reg_png, width="100%", style={"margin": "0", "display": "block"}).text}</div>
      <div style="flex:1; min-width:0; display:flex; flex-direction:column; gap:.65rem">
        <div style="padding:.75rem .9rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Global Signal (GSR)</strong><br>Brain mean; shifts correlations, weak in awake fUSI.
        </div>
        <div style="padding:.75rem .9rem; border:1px solid #e94b5f; border-radius:12px; background:#111720">
          <strong>CompCor (aCompCor / tCompCor)</strong><br>Noise-ROI PCs; <strong>aCompCor</strong> leads in awake benchmarks.
        </div>
        <div style="padding:.75rem .9rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Motion &amp; physiology</strong><br>Registration params · tissue velocity · cardiac / resp.
        </div>
      </div>
    </div>

    <div style="color:#9fb7bc; font-size:.86em">
      <strong style="color:#f5c2ca">Tools:</strong> ConfUSIus · Nilearn · IcoStudio / IcoLab &nbsp;<em>(task fUSI: include confounds in the GLM)</em>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(fig_png, mo, np, plt):
    _rng = np.random.default_rng(42)
    _t = np.linspace(0, 120, 300)
    _sig = 3.0 * np.sin(2 * np.pi * 0.03 * _t) + _rng.normal(0, 2.0, len(_t))
    for _center, _amp in ((32, 34), (78, 42), (83, 28)):
        _sig += _amp * np.exp(-0.5 * ((_t - _center) / 1.4) ** 2)
    _thresh = 15.0
    _bad = _sig > _thresh

    _fig, _ax = plt.subplots(figsize=(5.6, 3.4))
    _ax.set_facecolor("none")
    _ax.plot(_t, _sig, color="#3ad9a4", lw=1.6, label="Signal / QC metric")
    _ax.axhline(_thresh, color="#f5c2ca", ls="--", lw=1.3, label="Threshold")
    _ax.fill_between(
        _t, -10, 55, where=_bad, color="#e94b5f", alpha=0.32, label="Censored frames"
    )
    _ax.set_xlim(0, 120)
    _ax.set_ylim(-10, 55)
    _ax.set_xlabel("Time (s)", color="#c9d1d9")
    _ax.set_ylabel("Relative CBV (%)", color="#c9d1d9")
    _ax.tick_params(colors="#9fb7bc")
    for _s in ("bottom", "left"):
        _ax.spines[_s].set_color("#4b5563")
    _ax.spines[["top", "right"]].set_visible(False)
    _ax.legend(frameon=False, fontsize=11, loc="upper left", labelcolor="#f8f9fb")
    _fig.tight_layout()
    _scrub_png = fig_png(_fig)

    mo.md(f"""
    # Scrubbing

    <div style="display:flex; align-items:center; gap:1.3rem; margin:.8rem 0">
      <div style="flex:1.15; min-width:0">{mo.image(_scrub_png, width="100%", style={"margin": "0", "display": "block"}).text}</div>
      <div style="flex:1; min-width:0; display:flex; flex-direction:column; gap:.65rem">
        <div style="padding:.75rem .9rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Last-resort censoring</strong><br>Drop frames with residual motion spikes.
        </div>
        <div style="padding:.75rem .9rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Detection metrics</strong><br>rDVARS · rGS · FD · tissue velocity (GV).
        </div>
        <div style="padding:.75rem .9rem; border:1px solid #e94b5f; border-radius:12px; background:#111720">
          <strong>Often optional</strong><br>Adaptive SVD + aCompCor lets you keep more data.
        </div>
      </div>
    </div>

    <div style="color:#9fb7bc; font-size:.86em">
      <strong style="color:#f5c2ca">Tools:</strong> ConfUSIus · Nilearn · IcoStudio / IcoLab
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Denoising tools

    <div style="display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:.9rem; margin:1.3rem 0">
      <div style="padding:1rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
        <strong>IcoStudio / IcoLab</strong><br><br>
        Built-in, curated preprocessing.<br>
        <span style="color:#9fb7bc; font-size:.88em">Proprietary; pipeline not documented online.</span>
      </div>
      <div style="padding:1rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
        <strong>Nilearn</strong><br><br>
        fMRI standard adapted to fUSI in the literature.<br>
        <span style="color:#9fb7bc; font-size:.88em">Lindquist et al. order; some defaults fit fMRI better than fUSI.</span>
      </div>
      <div style="padding:1rem; border:2px solid #e94b5f; border-radius:12px; background:#111720">
        <strong>ConfUSIus</strong><br><br>
        Adapts Nilearn’s pipeline for fUSI (Lindquist et al.).<br>
        <span style="color:#f5c2ca; font-size:.88em">Fixes fUSI pitfalls (e.g. long cubic-spline interpolations).</span>
      </div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="width:4.5rem; height:5px; border-radius:2px; background:var(--primary); margin:0 auto 1rem"></div>
      <div role="heading" aria-level="1" style="font-family:var(--marimo-heading-font); font-size:clamp(2.75rem, 8cqw, 7rem); font-weight:700; line-height:1.1; text-align:center">Statistical analysis</div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="width:4.5rem; height:5px; border-radius:2px; background:var(--primary); margin:0 auto 1rem"></div>
      <div role="heading" aria-level="1" style="font-family:var(--marimo-heading-font); font-size:clamp(2.75rem, 8cqw, 7rem); font-weight:700; line-height:1.1; text-align:center">Hands-on</div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="width:4.5rem; height:5px; border-radius:2px; background:var(--primary); margin:0 auto 1rem"></div>
      <div role="heading" aria-level="1" style="font-family:var(--marimo-heading-font); font-size:clamp(2.75rem, 8cqw, 7rem); font-weight:700; line-height:1.1; text-align:center">Go open</div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Tools, datasets & community

    - **Connect the tools:** Echoframe, EffUSIve, fUSI-BIDS, ConfUSIus, OfUSA, PyfUS, Pepe fMRI, fUSI-RABIES & NIPY
    - **Share datasets:** make analyses reproducible and comparisons possible
    - **Join in:** report issues, improve documentation & contribute workflows
    """)
    return


@app.cell(hide_code=True)
def _():
    from pathlib import Path
    from urllib.parse import quote

    import confusius as cf
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np

    from puw_2026_analysis_module import eiffel, figures
    from puw_2026_analysis_module.presentation import (
        CARD,
        FIXED,
        MOVING,
        captioned,
        fig_png,
        file_listing,
        fragment,
        intro_figure,
        intro_topic,
        keep_napari_live,
        row,
        show_progress_in_marimo,
        swap_stops,
    )

    # The deck theme is dark (pyproject: tool.marimo.display.theme), so figures are
    # transparent with light text.
    plt.style.use("dark_background")
    plt.rcParams.update(
        {
            "font.size": 15,
            "axes.titlesize": 17,
            "figure.facecolor": "none",
            "savefig.facecolor": "none",
        }
    )

    # ConfUSIus draws its progress for a terminal or for Jupyter: send it to the cells.
    show_progress_in_marimo()
    # marimo runs no Qt event loop: let napari windows respond between the runs of the cells.
    keep_napari_live()
    return (
        CARD,
        FIXED,
        MOVING,
        Path,
        captioned,
        cf,
        eiffel,
        fig_png,
        figures,
        file_listing,
        fragment,
        intro_figure,
        intro_topic,
        mo,
        np,
        plt,
        quote,
        row,
        swap_stops,
    )


if __name__ == "__main__":
    app.run()
