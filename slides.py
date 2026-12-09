import marimo

__generated_with = "0.26.2.dev30"
app = marimo.App(
    width="full",
    app_title="PUW 2026 — fUSI analysis & open-source tools",
    layout_file="layouts/slides.slides.json",
    css_file="theme.css",
)


@app.cell(hide_code=True)
def _(Path, mo):
    # The QR code leads to these slides online.
    _repository = mo.image(Path("assets/qr-slides.png"), height="18cqh").text
    mo.md(f"""
    <div style="position:relative; display:grid; align-content:center; gap:3cqh; height:90cqh; text-align:center">
      <div style="position:absolute; top:-10cqh; right:-1cqw">{_repository}</div>
      <div style="color:#9fb7bc; font-size:2.6cqw; font-weight:700; letter-spacing:.12em; text-transform:uppercase">Paris Ultrasound Workshop</div>
      <div role="heading" aria-level="1" style="font-family:var(--marimo-heading-font); font-size:9.2cqw; line-height:1.05; font-weight:700">fUSI analysis &amp;<br><span style="color:#e94b5f">open-source tools</span></div>
      <div style="font-size:2.9cqw">Jean-Charles Mariani<sup>1</sup> · Samuel Le Meur-Diebolt<sup>2</sup> · Felipe Cybis Pereira<sup>3</sup></div>
      <div style="color:#9fb7bc; font-size:2.5cqw">9 December 2026</div>
      <div style="margin-top:2cqh; color:#9fb7bc; font-size:1.5cqw; line-height:1.6">
        <sup>1</sup> Functional Neuroimaging Laboratory, Istituto Italiano di Tecnologia, Center for Neuroscience and Cognitive Systems @UniTn, Rovereto, Italy<br>
        <sup>2</sup> UCL Institute of Ophthalmology, University College London, London, UK<br>
        <sup>3</sup> Paris Brain Institute, Paris, France
      </div>
    </div>
    """)


@app.cell(hide_code=True)
def _(talk_outline):
    talk_outline("Preamble")


@app.cell(hide_code=True)
def _(Path, captioned, fragment, mo, row):
    _assets = Path("assets/preamble")

    def _study(filename, reference, height, step=None):
        """A published fUSI figure above its reference, shown at key press `step`."""
        study = captioned(_assets / filename, reference, height)
        return study if step is None else fragment(study, step)

    # Five fUSI studies, added one by one.
    mo.vstack(
        [
            mo.md("# What you see"),
            row(
                [
                    _study("mace-2011.webp", "Macé et al., 2011", "32cqh"),
                    _study("norman-2021.webp", "Norman et al., 2021", "32cqh", 0),
                    _study("bergel-2026.webp", "Bergel et al., 2026", "32cqh", 3),
                ],
                gap=2,
            ),
            row(
                [
                    _study("opioids.webp", "Mariani et al., 2026", "26cqh", 1),
                    _study("demene-2018.webp", "Demené et al., 2018", "26cqh", 2),
                ],
                gap=2,
            ),
        ],
        gap=1.5,
    )


@app.cell(hide_code=True)
def _(Path, mo, row, swap_stops):
    _assets = Path("assets/preamble")

    def _animal(name, alt, height="33cqh"):
        return mo.image(_assets / f"{name}.webp", alt=alt, height=height)

    _question = mo.Html(
        "<span style='color: var(--primary); font-size: 4em; font-weight: 700'>? →</span>"
    )
    _maps = mo.image(
        _assets / "opioids.webp",
        alt="fUSI maps of the response to opioids",
        height="30cqh",
    )
    # Key press 1 swaps the animals for the question: from a mouse to its brain maps.
    mo.vstack(
        [
            mo.md("# What we image"),
            swap_stops(
                [
                    mo.vstack(
                        [
                            row(
                                [
                                    _animal("lizard", "A lizard"),
                                    _animal("infant", "A human infant"),
                                    _animal("chimpanzee", "A chimpanzee"),
                                ],
                                gap=1.5,
                            ),
                            row(
                                [_animal("rat", "A rat"), _animal("mouse", "A mouse")],
                                gap=1.5,
                            ),
                        ],
                        gap=1.5,
                    ),
                    row(
                        [_animal("mouse", "A mouse", "30cqh"), _question, _maps], gap=2
                    ),
                ],
                height="75cqh",
            ),
        ],
        gap=1.5,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Principles of neuroimaging

    ## What brain images are and how to analyze them

    - **Concepts:** neuroimaging, fUSI data, task and rest
    - **Data:** space, time, contrast
    - **Analysis:** standardization → registration → preprocessing → statistics
    """)


@app.cell(hide_code=True)
def _(Path, labelled, mo, row, swap_stops):
    _assets = Path("assets/preamble")

    def _picture(name, alt, height):
        return mo.image(_assets / f"{name}.webp", alt=alt, height=height)

    _escher = _picture("escher-reptiles", "Reptiles, by M. C. Escher", "68cqh")
    _points = [
        "Transform from one space to the other",
        "Select the features of the image that best characterize the object",
    ]

    def _imaging(shown):
        """Escher's Reptiles, beside the first `shown` points about imaging.

        The hidden points keep their place, so the picture does not move.
        """
        items = "".join(
            f"<li style='visibility: {'visible' if n < shown else 'hidden'}'>{point}</li>"
            for n, point in enumerate(_points)
        )
        text = mo.Html(
            f"<div style='width: 40cqw; visibility: {'visible' if shown else 'hidden'}'>"
            f"<strong>Imaging:</strong><ul>{items}</ul></div>"
        )
        return row([text, _escher], gap=3)

    # The arrow from the object to its image. Its empty label keeps it level with the
    # pictures, which are below their labels.
    _arrow = labelled(
        mo.Html(
            '<svg viewBox="0 0 100 20" style="width: 9cqw; display: block"'
            ' role="img" aria-label="becomes">'
            '<line x1="0" y1="10" x2="86" y2="10" stroke="currentColor" stroke-width="3"/>'
            '<polygon points="84,3 100,10 84,17" fill="currentColor"/></svg>'
        ),
        "&nbsp;",
    )
    _object = labelled(_picture("lizard-photo", "A lizard", "55cqh"), "Object")
    _image = labelled(
        _picture("lizard-drawing", "A drawing of a lizard", "55cqh"), "Image"
    )

    def _hidden(content):
        """Content that keeps its place on the slide, unseen."""
        return mo.Html(f"<div style='visibility: hidden'>{content.text}</div>")

    # "neuro" is struck at the first key press and unstruck at the last one, after the
    # slide empties. The strike is a line over the word, so that it can go away again.
    _neuro = (
        "<span style='position: relative'>neuro"
        "<span class='fragment fade-out' data-fragment-index='8'>"
        "<span class='fragment' data-fragment-index='0' style='position: absolute;"
        " left: 0; right: 0; top: 55%; border-top: 0.07em solid currentColor'></span>"
        "</span></span>"
    )

    # Key press 0 strikes "neuro". Each next one shows the next stop: an object, then its
    # image, then what imaging does, then a hammer and a screw, then nothing.
    mo.vstack(
        [
            mo.md(f"# What is {_neuro}imaging?"),
            swap_stops(
                [
                    mo.Html(""),
                    row([_object, _hidden(_arrow), _hidden(_image)], gap=3),
                    row([_object, _arrow, _image], gap=3),
                    _imaging(0),
                    _imaging(1),
                    _imaging(2),
                    row(
                        [
                            _picture("hammer", "A hammer", "55cqh"),
                            _picture("screw", "A screw", "55cqh"),
                        ],
                        gap=5,
                    ),
                    mo.Html(""),
                ],
                start=1,
                height="75cqh",
            ),
        ],
        gap=1.5,
    )


@app.cell(hide_code=True)
def _(Path, inline_svg, labelled, mo, swap_stops):
    _assets = Path("assets/preamble")
    _brain = mo.image(
        _assets / "brain-anatomy.webp", alt="A rotating human brain", height="65cqh"
    )
    _brains = mo.vstack(
        [
            mo.image(
                _assets / "the-brains.webp",
                alt="The brains of animals, from fish to man",
                height="68cqh",
            ),
            mo.md(
                "<span style='font-size: 0.6em; opacity: 0.6'>J. Arthur Thompson</span>"
            ),
        ],
        align="center",
        gap=0.3,
    )
    _anatomy = inline_svg(
        _assets / "neuroanatomy.svg",
        "Four coronal slices of a mouse brain and four of a human brain, with the same"
        " regions colored in both",
        "70cqh",
    )
    _morph = mo.image(
        _assets / "registration-morph.webp",
        alt="Four brain slices morphing into one another",
        height="65cqh",
    )
    # Each key press shows the next stop.
    mo.vstack(
        [
            mo.md("# Brain space"),
            swap_stops(
                [
                    labelled(_brain, "&nbsp;"),
                    labelled(_brain, "The brain"),
                    labelled(_brains, "The brains"),
                    _anatomy,
                    labelled(_morph, "Registration"),
                ],
                height="75cqh",
            ),
        ],
        gap=1.5,
    )


@app.cell(hide_code=True)
def _(Path, labelled, mo, row, swap_stops):
    _assets = Path("assets/preamble")

    def _slice(name, alt, height="65cqh"):
        return mo.image(_assets / f"{name}.webp", alt=alt, height=height).center()

    def _carpet(name, height):
        return mo.image(
            _assets / f"carpet-{name}.webp",
            alt=f"Carpet plot of {name} activity",
            height=height,
        )

    # The carpet plot: one row for each voxel, one column for each time.
    _carpet_axes = mo.Html(
        "<div style='display: grid; grid-template-columns: auto auto; align-items: center;"
        " gap: 0.4em'><span style='writing-mode: vertical-rl; transform: rotate(180deg)'>"
        f"Space</span>{_carpet('rest', '32cqh').text}<span></span>"
        "<span style='text-align: center'>Time →</span></div>"
    )
    _carpets = mo.Html(
        "<div style='display: grid; grid-template-columns: repeat(2, auto); gap: 2cqh 3cqw;"
        " justify-content: center'>"
        + "".join(
            labelled(_carpet(name, "26cqh"), label).text
            for name, label in [
                ("rest", "Resting"),
                ("epilepsy", "Epilepsy"),
                ("pharmacology", "Pharmacology"),
                ("task", "Task"),
            ]
        )
        + "</div>"
    )

    def _time(mask, carpet):
        """The fUSI image, its brain if `mask`, and the carpet beside it if `carpet`.

        The image keeps its size and place at every stop: a hidden carpet keeps its room.
        """
        if mask:
            image = _slice(
                "fusi-slice-mask",
                "The same fUSI image, with the brain highlighted",
                "55cqh",
            )
        else:
            image = _slice("fusi-slice", "A fUSI image of a coronal slice", "55cqh")
        axes = _carpet_axes.text
        if not carpet:
            axes = f"<div style='visibility: hidden'>{axes}</div>"
        return row([image, mo.Html(axes)], gap=3)

    # Each key press shows the next stop: a fUSI image, its brain, then the brain as voxels
    # over time beside it, then carpets of four kinds of experiment.
    mo.vstack(
        [
            mo.md("# Brain time"),
            swap_stops(
                [_time(False, False), _time(True, False), _time(True, True), _carpets],
                height="75cqh",
            ),
        ],
        gap=1.5,
    )


@app.cell(hide_code=True)
def _(Path, mo, row, swap_stops):
    _assets = Path("assets/preamble")

    def _picture(name, alt, height):
        return mo.image(_assets / f"{name}.webp", alt=alt, height=height)

    # Neurons of several sizes, placed as in the original slide: left, top and width, in
    # percent of their box.
    _NEURONS = [
        (0.0, 14.2, 29.8),
        (23.6, 37.9, 41.0),
        (54.6, 24.9, 23.3),
        (61.1, 66.0, 38.9),
        (31.3, 69.9, 29.8),
        (0.0, 61.7, 20.9),
        (23.6, 56.8, 12.1),
        (32.7, 29.7, 12.1),
        (54.6, 43.4, 12.1),
        (64.6, 59.3, 12.1),
        (82.3, 47.6, 8.8),
        (14.7, 47.6, 8.8),
        (49.0, 61.7, 8.8),
        (5.9, 90.3, 8.8),
        (37.5, 0.0, 32.2),
    ]
    _neuron = mo.image(_assets / "neuron.webp", alt="", width="100%").text
    _neurons = mo.Html(
        "<div role='img' aria-label='Many neurons' style='position: relative;"
        " height: 70cqh; aspect-ratio: 0.825; margin: 0 auto'>"
        + "".join(
            f"<div style='position: absolute; left: {left}%; top: {top}%; width: {width}%'>"
            f"{_neuron}</div>"
            for left, top, width in _NEURONS
        )
        + "</div>"
    )
    _network = _picture("network", "A brain-shaped network", "50cqh")
    _tissue = {
        panel: _picture(f"tissue-{panel}", alt, "36cqh")
        for panel, alt in [
            ("a", "A brain section"),
            ("b", "The vessels of the brain"),
            ("c", "The vessels of the brain, magnified"),
        ]
    }
    _microscopy = _picture(
        "microscopy", "Neurons and a blood vessel under a microscope", "50cqh"
    )

    def _vessels(tissue=None, microscopy=False):
        """The network, the `tissue` panel beside it, and the microscopy if `microscopy`.

        Every picture keeps its place at every stop: the panels share one place, as wide
        as the widest, and what is not shown yet keeps its room, unseen.
        """
        panels = "".join(
            f"<div style='grid-area: 1 / 1; visibility: {'visible' if name == tissue else 'hidden'}'>"
            f"{picture.text}</div>"
            for name, picture in _tissue.items()
        )
        slot = mo.Html(
            f"<div style='display: grid; place-items: center'>{panels}</div>"
        )
        film = _microscopy.text
        if not microscopy:
            film = f"<div style='visibility: hidden'>{film}</div>"
        return row([_network, slot, mo.Html(film)], gap=3)

    # Each key press shows the next stop: from one neuron to the vessels that fUSI sees.
    mo.vstack(
        [
            mo.md("# From neurons to voxels"),
            swap_stops(
                [
                    _picture("neuron", "A neuron", "60cqh").center(),
                    _neurons,
                    _vessels(),
                    _vessels("a"),
                    _vessels("b"),
                    _vessels("c"),
                    _vessels("c", microscopy=True),
                ],
                height="75cqh",
            ),
        ],
        gap=1.5,
    )


@app.cell(hide_code=True)
def _(Path, labelled, mo, row, swap_stops):
    _assets = Path("assets/preamble")

    def _panel(name, label, color):
        return labelled(
            mo.image(_assets / f"{name}.webp", alt=label, height="30cqh"), label, color
        )

    def _operator(symbol):
        return mo.Html(f"<span style='font-size: 2.5em; opacity: 0.6'>{symbol}</span>")

    # Key press 1 swaps the model of the response for a brain that responds.
    mo.vstack(
        [
            mo.md("# Task"),
            swap_stops(
                [
                    row(
                        [
                            _panel("events", "Events / stimuli", "#e94b5f"),
                            _operator("∗"),
                            _panel("hrf", "Hemodynamic response function", "#68bded"),
                            _operator("="),
                            _panel("prediction", "Predicted BOLD signal", "#ce9af5"),
                        ],
                        gap=1.5,
                    ),
                    mo.image(
                        _assets / "brain-response.webp",
                        alt="A brain responding to a task, with its time course",
                        height="68cqh",
                    ).center(),
                ],
                height="75cqh",
            ),
        ],
        gap=1.5,
    )


@app.cell(hide_code=True)
def _(Path, inline_svg, mo, swap_stops):
    _assets = Path("assets/preamble")

    def _diagram(name, alt):
        return inline_svg(_assets / f"{name}.svg", alt, "72cqh")

    _fc = mo.image(
        _assets / "fc-brain.webp",
        alt="Functional connectivity of a brain at rest",
        height="68cqh",
    )
    # Each key press shows the next stop: a task recording, its mean over time, its mean
    # over voxels, then a resting brain.
    mo.vstack(
        [
            mo.md("# Task vs. rest"),
            swap_stops(
                [
                    _diagram("task-carpet", "Carpet plot of a task recording"),
                    _diagram(
                        "task-mean-time",
                        "The carpet plot at each stimulus, averaged over time into a map"
                        " of the brain response",
                    ),
                    _diagram(
                        "task-mean-voxels",
                        "The carpet plot around each stimulus, averaged over voxels into"
                        " the time course of the response",
                    ),
                    mo.Html(
                        "<a href='https://drive.google.com/file/d/1TlHIxHK-qwPQzwrbFOkOZDGkB_fP5Adz/view?usp=sharing'"
                        f" target='_blank' rel='noopener'>{_fc.text}</a>"
                    ).center(),
                ],
                height="75cqh",
            ),
        ],
        gap=1.5,
    )


@app.cell(hide_code=True)
def _(Path, mo):
    mo.vstack(
        [
            mo.md("# Task vs. rest"),
            mo.Html(
                '<div class="task-rest-carpet">'
                + mo.image(
                    Path("assets/preamble/task-rest-carpet.webp"),
                    alt="Carpet plot showing fUSI signals across voxels and time",
                    width="100%",
                ).text
                + '<div class="task-rest-carpet-time">Time →</div>'
                + '<div class="task-rest-carpet-voxels">Voxels</div></div>'
            ),
        ],
    )


@app.cell(hide_code=True)
def _(Path, figures, fragment, mo):
    _assets = Path("assets/preamble")
    _events, _measured, _rest_a, _rest_b, _rest_c = figures.render_task_rest_traces()

    def _chart(picture, label, alt):
        return mo.Html(
            f'<div class="task-rest-chart-label">{label}</div>'
            + mo.image(picture, width="100%", alt=alt).text
        )

    def _dot(index, left, top, color, kind=""):
        return fragment(
            mo.Html('<span aria-hidden="true"></span>'),
            index,
            f"task-rest-dot {kind}",
            f"left:{left}%;top:{top}%;background:{color}",
        ).text

    _task_chart = fragment(
        _chart(
            _measured,
            "Measured CBV",
            "Simulated example of a measured cerebral blood volume response to three stimuli",
        ),
        0,
    )
    _event_chart = fragment(
        _chart(_events, "Stimulus events", "Three stimulus events at known times"),
        1,
    )
    _task_caption = fragment(
        mo.Html(
            "<strong>First-order statistics</strong><br>Estimate the task-evoked response."
        ),
        1,
    )
    _task_heading = fragment(mo.Html("<h2>Task</h2>"), 0)
    _task = (
        f"<div>{_task_heading.text}{_task_chart.text}{_event_chart.text}"
        f"{_task_caption.text}</div>"
    )

    _blue, _green, _amber = figures.REST_TRACE_COLORS
    _brain_image = mo.image(
        _assets / "task-rest-brain.webp",
        alt="Coronal mouse brain slice with illustrative cortical and thalamic markers",
        width="100%",
    )
    _brain = (
        f'<div class="task-rest-brain-panel"><div class="task-rest-brain">{_brain_image.text}'
        f"{_dot(0, 15, 39, figures.TASK_RESPONSE_COLOR)}"
        f"{_dot(2, 24.9, 20.4, _blue)}"
        f"{_dot(3, 75.1, 20.4, _green, 'current-visible')}"
        f"{_dot(4, 40, 54, _amber)}</div></div>"
    )

    _rest_heading = fragment(mo.Html("<h2>Rest</h2>"), 2)
    _rest_first = fragment(
        _chart(
            _rest_a,
            "Region A · left S1",
            "Simulated trace from left somatosensory cortex",
        ),
        2,
    )
    _rest_second = fragment(
        _chart(
            _rest_b,
            "Region B · right S1 · high correlation",
            "Simulated right somatosensory trace with high correlation to region A",
        ),
        3,
        "current-visible",
    )
    _rest_third = fragment(
        _chart(
            _rest_c,
            "Region C · thalamus · low correlation",
            "Simulated thalamic trace with low correlation to region A",
        ),
        4,
    )
    _rest_caption = fragment(
        mo.Html(
            "<strong>Second-order statistics</strong><br>"
            "Measure the correlation between regions."
        ),
        3,
    )
    _rest = (
        f"<div>{_rest_heading.text}{_rest_first.text}"
        f'<div class="task-rest-replacement">{_rest_second.text}{_rest_third.text}</div>'
        f"{_rest_caption.text}</div>"
    )
    _comparison = fragment(
        mo.Html(f'<div class="task-rest-grid">{_task}{_brain}{_rest}</div>'),
        5,
        "fade-out",
    )
    _seed_picture = mo.image(
        _assets / "task-rest-seed-map.webp",
        alt="Seed-based map across four coronal slices with the cortical seed outlined",
        width="100%",
    )
    _seed_map = fragment(
        mo.Html(
            f'{_seed_picture.text}<div class="task-rest-seed-credit">'
            "Pepe et al. 2026 <em>in press</em></div>"
        ),
        5,
        "task-rest-seed-map",
    )

    mo.vstack(
        [
            mo.md("# Task vs. rest"),
            mo.Html(
                f'<div class="task-rest-stage">{_comparison.text}{_seed_map.text}</div>'
            ),
        ],
    )


@app.cell(hide_code=True)
def _(Path, fragment, mo):
    _assets = Path("assets/preamble")

    def _illustration(filename, alt):
        return mo.image(_assets / filename, alt=alt, width="100%").text

    def _panel(label, content, step):
        return fragment(mo.Html(f"<h2>{label}</h2>{content}"), step).text

    _space = _panel(
        "Space",
        _illustration("task-rest-brain.webp", "Coronal mouse brain slice"),
        0,
    )
    _time = _panel(
        "Time",
        _illustration("task-rest-carpet.webp", "Carpet plot of voxels over time"),
        1,
    )
    _contrast = _panel(
        "Contrast",
        '<div class="summary-contrast"><span>CBV</span>'
        + _illustration("summary-contrast.webp", "Grayscale CBV contrast ramp")
        + '<div class="summary-contrast-range"><span>−σ</span><span>+σ</span></div></div>',
        2,
    )
    _activation = _illustration(
        "summary-activation.webp",
        "Single-subject activation map with highlighted responses",
    )
    _correlation = _illustration(
        "summary-correlation.webp", "Population correlation map with the seed outlined"
    )
    _first_order = fragment(
        mo.Html(
            '<div class="summary-result activation">'
            '<span class="summary-result-arrow" aria-hidden="true">↙</span>'
            '<div class="summary-result-caption">'
            "<h2>First-order statistics</h2>Activation maps</div>"
            f'<div class="summary-map">{_activation}</div></div>'
        ),
        3,
    ).text
    _second_order = fragment(
        mo.Html(
            '<div class="summary-result correlation">'
            '<span class="summary-result-arrow" aria-hidden="true">↘</span>'
            f'<div class="summary-map">{_correlation}'
            '<div class="summary-credit">Pepe et al. 2026 <em>in press</em></div></div>'
            '<div class="summary-result-caption">'
            "<h2>Second-order statistics</h2>Correlation maps</div></div>"
        ),
        4,
    ).text
    _levels = fragment(
        mo.Html(
            '<div class="summary-levels"><span>Single subject</span>'
            "<span>Population</span></div>"
        ),
        5,
    ).text
    mo.vstack(
        [
            mo.md("# Preamble · Recap"),
            mo.Html(
                '<div class="summary-overview">'
                f'<div class="summary-dimensions">{_space}{_time}{_contrast}</div>'
                f'<div class="summary-statistics">{_first_order}{_second_order}</div>'
                f"{_levels}</div>"
            ),
        ],
    )


@app.cell(hide_code=True)
def _(talk_outline):
    talk_outline("Data acquisition")


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="font-family:var(--marimo-heading-font); font-size:clamp(1.2rem, 2.5cqw, 2.2rem); font-weight:600; color:var(--primary); margin-bottom:.6rem">Data acquisition</div>
      <div role="heading" aria-level="2" style="font-family:var(--marimo-heading-font); font-size:clamp(2.2rem, 6cqw, 5.5rem); font-weight:700; line-height:1.1; text-align:center">What makes a fUSI system?</div>
    </div>
    """)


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
    # What makes a fUSI system?

    <span class="acquisition-cut" hidden></span>

    <div style="display:flex; gap:.6rem; margin:1.5rem 0">{_cards}</div>
    """)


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
    - **Volumetric:** large FOV at lower SNR and higher cost.
    - **Manufacturers:** Vermon, Iconeus, ULSO, HYUS, Imasonics, Daxsonics, etc.

    <small>Probe photos: [Iconeus](https://iconeus.com/products/probes/).</small>
    """)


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
            ("visualsonics-vevo-f2xc", "VisualSonics", "Vevo F2xc"),
            ("verasonics-nxt", "Verasonics", "Vantage NXT"),
            ("us4us-us4r", "us4us", "us4R"),
            ("opensonics-openexplorer", "OpenSonics", "OpenExplorer"),
        )
    )
    mo.md(f"""
    # Ultrasound scanners

    <span class="acquisition-cut" hidden></span>

    <div style="display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); gap:.5rem; margin:1.5rem 0">{cards}</div>

    **Budget? · Expertise? · Probe compatibility?** · **Frequency and pulse rate?** · **Acquisition software and data export?** · **Fit and sync with other equipment?**
    """)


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
            ("Iconeus One", "IcoScan", True),
            ("Verasonics", "AUTC (proprietary) / EffUSIve (open-source)", True),
            ("VisualSonics Vevo F2xc", "VADA", False),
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
        <tr>{_workflow_cell("Scanner", header=True)}{_workflow_cell("Software", header=True)}{_workflow_cell("fUSI software", header=True, centered=True)}</tr>
      </thead>
      <tbody>{_workflow_rows}</tbody>
    </table>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="font-family:var(--marimo-heading-font); font-size:clamp(1.2rem, 2.5cqw, 2.2rem); font-weight:600; color:var(--primary); margin-bottom:.6rem">Data acquisition</div>
      <div role="heading" aria-level="2" style="font-family:var(--marimo-heading-font); font-size:clamp(2.2rem, 6cqw, 5.5rem); font-weight:700; line-height:1.1; text-align:center">Neuronavigation</div>
    </div>
    """)


@app.cell(hide_code=True)
def _(Path, mo):
    mo.md(f"""
    # Manual neuronavigation

    <span class="acquisition-cut" hidden></span>

    <div style="font-size:.85em; line-height:1.35"><strong>Whole-brain volume?</strong> Usually no need to target a plane during acquisition.<br><strong>Comparing 2D slices across animals?</strong> Use prior registration & landmarks to find the same plane.</div>

    <div style="width:min(100%, 116cqh); margin:.2rem auto">
      {mo.image(Path("assets/navigation-coronal-ccf.png"), alt="Doppler slices at CCF AP 4.8, 7.0, and 9.2 mm, above the matching filled Allen atlas labels", width="100%", style={"margin": "0", "display": "block"}).text}
    </div>

    <small style="display:block; font-size:.65em; line-height:1.25">Template: [Brunner, Grillet et al. (2021)](https://doi.org/10.1038/s41596-021-00548-8) · [Macé &amp; Montaldo (2020)](https://doi.org/10.5281/zenodo.4905862). Atlas: [Allen CCFv3](https://doi.org/10.1016/j.cell.2020.04.007) via BrainGlobe.</small>
    """)


@app.cell(hide_code=True)
def _(Path, mo):
    def _picture(path, alt):
        # Both figures are as high: each column is as wide as its figure. No margin: the
        # markdown would add one.
        return mo.image(
            Path(path),
            alt=alt,
            height="50cqh",
            style={"display": "block", "margin": "0"},
        ).text

    _bps = _picture(
        "assets/navigation-rodent-bps.webp",
        "Mouse example: align a 3D vessel map to the Allen atlas and move the motorized probe to the target plane",
    )
    _tracking = _picture(
        "assets/navigation-human-tracking.webp",
        "Ultrasound probe path reconstructed from optical tracking of the probe and personalized helmet",
    )
    # A heading wraps to the width of its figure, instead of widening its column.
    _heading = "color:var(--primary); width:0; min-width:100%"
    mo.md(f"""
    # Neuronavigation software

    <span class="acquisition-cut" hidden></span>

    <div style="display:grid; grid-template-columns:auto auto; justify-content:center; gap:.6rem 2.5rem; align-items:end; margin:.6rem 0">
      <strong style="{_heading}">Mice & rats · Iconeus BPS</strong>
      <strong style="{_heading}">Larger brains · PLUS + OpenIGTLink + SlicerIGT</strong>
      {_bps}
      {_tracking}
    </div>

    <small style="display:block; font-size:.65em; line-height:1.25">Mouse: [Iconeus BPS](https://iconeus.com/products/software-suite/) · Nouhoum et al. (2021), [Fig. 1](https://doi.org/10.1038/s41598-021-94764-7) · CC BY 4.0. Human: Soloukey et al. (2025), [Fig. 1B](https://pmc.ncbi.nlm.nih.gov/articles/PMC12175903/) · CC BY 4.0. Open tools: [PLUS](https://plustoolkit.github.io/) · [OpenIGTLink](https://openigtlink.org/) · [SlicerIGT](https://www.slicerigt.org/).</small>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="font-family:var(--marimo-heading-font); font-size:clamp(1.2rem, 2.5cqw, 2.2rem); font-weight:600; color:var(--primary); margin-bottom:.6rem">Data acquisition</div>
      <div role="heading" aria-level="2" style="font-family:var(--marimo-heading-font); font-size:clamp(2.2rem, 6cqw, 5.5rem); font-weight:700; line-height:1.1; text-align:center">Metadata & synchronization</div>
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Metadata & synchronization

    <span class="acquisition-cut" hidden></span>

    <div style="display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1.35fr); gap:.8rem; margin:1rem 0">
      <div style="min-width:0; padding:.8rem 1rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:left">
        <div style="color:#68bded; font-weight:700">Save the metadata</div>
        <div style="display:grid; gap:.45rem; margin-top:.55rem; font-size:.82em; line-height:1.25">
          <div style="padding:.45rem .65rem; border-radius:8px; background:#1a2030"><strong>Context</strong><br>Subject · session · condition</div>
          <div style="padding:.45rem .65rem; border-radius:8px; background:#1a2030"><strong>Geometry</strong><br>Probe · pose · voxel size</div>
          <div style="padding:.45rem .65rem; border-radius:8px; background:#1a2030"><strong>Signal</strong><br>Sequence · data format · frame times</div>
        </div>
      </div>
      <div style="min-width:0; padding:.8rem 1rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:left">
        <div style="color:#f5c2ca; font-weight:700">Align the clocks</div>
        <svg viewBox="0 0 560 240" role="img" aria-label="Three shared timing pulses align the clocks of a Doppler volume stream, an on-off stimulus, and a fluctuating behaviour trace." style="display:block; width:100%; margin:.35rem 0">
          <g fill="#1a2030">
            <rect x="118" y="36" width="420" height="55" rx="8"/>
            <rect x="118" y="96" width="420" height="55" rx="8"/>
            <rect x="118" y="156" width="420" height="55" rx="8"/>
          </g>
          <path d="M157 30v181 M337 30v181 M517 30v181" stroke="#f392a1" stroke-width="1.6" stroke-dasharray="4 4" opacity=".8"/>
          <g fill="#f392a1">
            <circle cx="157" cy="27" r="3.5"/><circle cx="337" cy="27" r="3.5"/><circle cx="517" cy="27" r="3.5"/>
          </g>
          <path d="M130 63H526" stroke="#526176" stroke-width="1.2"/>
          <path d="M137 57v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12 m20 -12v12" stroke="#68bded" stroke-width="2.4" stroke-linecap="round"/>
          <path d="M130 134h63V112h76v22h91V112h92v22h74" fill="none" stroke="#e6bf77" stroke-width="2.4" stroke-linejoin="round"/>
          <path d="M130 189l8 -4 8 8 8 -6 8 1 8 5 8 -9 8 3 8 -5 8 11 8 -4 8 -12 8 3 8 8 8 -5 8 11 8 -5 8 2 8 -8 8 9 8 -2 8 -14 8 3 8 8 8 -5 8 9 8 -3 8 -7 8 5 8 -5 8 9 8 2 8 -11 8 8 8 -16 8 4 8 11 8 -6 8 10 8 -5 8 2 8 -12 8 10 8 -3 8 8 8 2 8 -8 8 3 8 -8 4 5" fill="none" stroke="#8cd9ac" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
          <g font-size="17" font-weight="600">
            <text x="157" y="17" text-anchor="middle" fill="#f5c2ca">Pulse 1</text><text x="337" y="17" text-anchor="middle" fill="#f5c2ca">Pulse 2</text><text x="517" y="17" text-anchor="middle" fill="#f5c2ca">Pulse 3</text>
            <text x="0" y="69" fill="#68bded">fUSI volumes</text><text x="0" y="129" fill="#e6bf77">Stimulus</text><text x="0" y="189" fill="#8cd9ac">Behaviour</text>
          </g>
          <path d="M118 225H535l-6 -4m6 4 -6 4" fill="none" stroke="#9fb7bc" stroke-width="1.4"/>
          <text x="112" y="230" text-anchor="end" fill="#9fb7bc" font-size="15">Time</text>
        </svg>
      </div>
    </div>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Which setup fits your experiment?

    <span class="acquisition-cut topic-start" hidden></span>

    <span class="setup-table" hidden></span>

    | Route | Expertise | Coverage | Motorized stage | Flexibility | Cost |
    | :-- | :--: | :--: | :--: | :--: | :--: |
    | **Iconeus One** | 🔧 | 2D · 3D | <span style="color:#75efbd" aria-label="Supported">✓</span> | 🧩 | €250k–700k |
    | **Vevo F2xc + VADA** | 🔧🔧 | 2D | — | 🧩🧩 | ~€300k |
    | **Verasonics + AUTC** | 🔧🔧🔧 | 2D · 3D | <span style="color:#75efbd" aria-label="Supported">✓</span> | 🧩🧩🧩 | ~€300k–400k |
    | **Verasonics + EffUSIve** | 🔧🔧🔧🔧 | 2D · 3D<sup>&#42;</sup> | <span style="color:#ffd43b" aria-label="Partly supported">~</span> | 🧩🧩🧩🧩 | €60k–240k |
    | **Verasonics + Custom** | 💀 | 2D · 3D | — | 🧩🧩🧩🧩🧩 | €60k–240k |

    <small style="display:block; font-size:.7em; line-height:1.3">Costs: approximate, from public quotes and clients reports. &#42;EffUSIve 3D planned Jan. 2027.</small>
    """)


@app.cell(hide_code=True)
def _(talk_outline):
    talk_outline("Open-source software")


@app.cell(hide_code=True)
def _(Path, mo):
    _tools = [
        (
            "OfUSA",
            "MATLAB GUI for power Doppler processing and analysis.",
            "Huang et al. (2025)",
            "https://doi.org/10.1101/2025.09.16.676515",
        ),
        (
            "PyfUS",
            "Python package for voxelwise clustering analysis.",
            "Lambert et al. (2025)",
            "https://doi.org/10.1016/j.neucom.2025.130899",
        ),
        (
            "deConfUSIon",
            "MATLAB GUI for power Doppler processing and analysis.",
            "Cagun et al. (2026)",
            "https://github.com/SonerCgu/deConfUSIon",
        ),
        (
            "ConfUSIus",
            "General-purpose Python package and GUI for fUSI.",
            "Le Meur-Diebolt &amp; Cybis Pereira (2026)",
            "https://doi.org/10.64898/2026.10.27.762250",
        ),
    ]
    # No margin: the markdown would add one.
    _logo = mo.image(
        Path("assets/confusius-logo.svg"),
        alt="ConfUSIus logo",
        height="11cqh",
        style={"display": "block", "margin": "0"},
    ).text
    # Every card starts grey. ConfUSIus's red border is an overlay shown at the first
    # key press, with its logo at the right and the sentence below, so the grid does
    # not move when they appear. The card leaves room for the logo.
    _highlight = (
        '<div class="fragment" data-fragment-index="0" style="position:absolute;'
        " inset:-1px; border:2px solid #e94b5f; border-radius:12px;"
        ' pointer-events:none">'
        f'<div style="position:absolute; right:.85rem; top:50%; transform:translateY(-50%)">'
        f"{_logo}</div></div>"
    )
    _cards = "".join(
        '<div style="position:relative; padding:.6rem .85rem; line-height:1.35;'
        " border-radius:12px; background:#111720; border:1px solid #2b3548;"
        f'{" padding-right:calc(11cqh + 1.7rem)" if name == "ConfUSIus" else ""}">'
        f"<strong>{name}</strong><br>{what}<br>"
        f'<a href="{url}" style="color:#e94b5f; font-size:.8em">{ref}</a>'
        f"{_highlight if name == 'ConfUSIus' else ''}</div>"
        for name, what, ref, url in _tools
    )
    mo.md(f"""
    # Software for fUSI analysis

    <span class="acquisition-cut topic-start" hidden></span>

    <div style="display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:.7rem; margin:.6rem 0; font-size:.9em">{_cards}</div>

    <div class="fragment" data-fragment-index="0">We use <strong>ConfUSIus</strong> for the hands-on examples.</div>
    """)


@app.cell(hide_code=True)
def _(talk_outline):
    talk_outline("Standardization")


@app.cell(hide_code=True)
def _(CARD, figures, fragment, mo, swap_stops):
    def _reference(text):
        """Where a picture comes from, in small."""
        return mo.md(f"<small>{text}</small>")


    # The slide opens on a story: a foot for each country.
    _history = mo.vstack(
        [
            mo.image(figures.render_foot_table(), height="58cqh").center(),
            # Some room, so that the source sits lower on the slide.
            mo.Html("<div style='height: 2cqh'></div>"),
            # The link goes to the page of the file, which names the author and the licence.
            _reference(
                "Source: [Wikipedia](https://commons.wikimedia.org/wiki/File:Fußmaße1.jpg)"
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
        """One word of FAIR. Its first letter shows first: its card comes at key press 1."""
        asks, drawing = _principles[word]
        later = 'class="fragment" data-fragment-index="1"'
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
    # The first key press swaps the story for the four letters. The second one shows the cards.
    _fair = mo.vstack(
        [
            _cards,
            fragment(
                _reference(
                    "FAIR: M. Wilkinson et al. (2016), "
                    "[Sci. Data 3, 160018](https://doi.org/10.1038/sdata.2016.18)."
                ),
                1,
            ),
        ],
        gap=2,
    )

    mo.vstack(
        [
            mo.md("# Data standardization · Why?"),
            swap_stops([_history, _fair]),
        ],
        gap=1.5,
    )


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


    # The six points show alone at first. One key press adds the modalities of today.
    _official = fragment(
        mo.Html("".join(_column(modality, datatypes) for modality, datatypes in _modalities.items())),
        2,
        style="display: flex; align-items: stretch; gap: 0.4rem",
    )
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
        3,
        # The column takes the height of the other columns.
        style="display: flex",
    )
    _table = mo.Html(
        '<div style="display: flex; align-items: stretch; gap: 0.4rem; font-size: 0.8em">'
        f"{_official.text}{_fusi.text}</div>"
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


@app.cell(hide_code=True)
def _(CARD, Path, file_listing, fragment, mo, row):
    # The levels of the folders of a BIDS dataset, from the outside to the data.
    _levels = '<span style="color: #9fb7bc">›</span>'.join(
        f'<span style="{CARD}; padding: 0.35rem 0.9rem">{level}</span>'
        for level in ("Project", "Subject", "Session", "Datatype", "Data")
    )
    _levels = mo.Html(
        '<div style="display: flex; justify-content: center; align-items: center; gap: 0.7rem; '
        f'font-size: 1.5em">{_levels}</div>'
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


    def _scan(code, invitation):
        """A QR code, with what it leads to on its right."""
        invitation = mo.md(
            f"<div style='text-align: left; font-size: 1.1em; line-height: 1.35'>{invitation}</div>"
        )
        return row([mo.image(Path(code), height="20cqh", rounded=True), invitation], gap=1.2)


    # One key press shows a dataset with these levels, and where to read and to talk about it.
    _dataset = fragment(
        mo.vstack(
            [
                row(
                    [_tree, mo.vstack([_card(ending) for ending in _files], align="stretch", gap=0.8)],
                    gap=2.5,
                ),
                row(
                    [
                        _scan(
                            "assets/qr-fusi-bids-proposal.png",
                            "<strong>Read</strong> the fUSI-BIDS<br>document.",
                        ),
                        _scan(
                            "assets/qr-fusi-bids-discord.png",
                            "<strong>Come talk to us</strong> on how<br>to BIDSify your dataset.",
                        ),
                    ],
                    gap=3.5,
                ),
            ],
            gap=1.5,
        ),
        0,
    )

    mo.vstack(
        [mo.md("# Data standardization · fUSI in BIDS"), _levels, mo.Html("<div style='height: 2cqh'></div>"), _dataset],
        gap=1.5,
    )


@app.cell(hide_code=True)
def _(figures, fragment, mo, row):
    def _share(step, share, whose):
        """A share of the researchers of the survey, in big, above what they failed to do."""
        share = f"<div style='font-size: 2.6em; font-weight: 700; color: #e94b5f'>&gt; {share}%</div>"
        what = f"<div style='line-height: 1.3'>failed to reproduce<br>{whose} experiment</div>"
        return fragment(mo.md(share + what), step)


    # The slide opens on its title alone. The first key press shows the survey.
    _survey = mo.vstack(
        [
            row(
                [
                    mo.image(figures.render_reproducibility_survey(), height="60cqh"),
                    mo.vstack(
                        [_share(1, 70, "another scientist's"), _share(2, 50, "their own")],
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
    mo.vstack([mo.md("# Code standardization · Why?"), fragment(_survey, 0)], gap=0.5)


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
                            _card(1, "Share code", "ConfUSIus · PyfUS · OfUSA · deConfUSIon"),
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


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Standardization · Code in the agentic era

    - Human-verified code has never been more necessary
    - Prefer reliable code libraries
    - It also saves tokens :P
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="font-family:var(--marimo-heading-font); font-size:clamp(1.2rem, 2.5cqw, 2.2rem); font-weight:600; color:var(--primary); margin-bottom:.6rem">Hands-on</div>
      <div role="heading" aria-level="2" style="font-family:var(--marimo-heading-font); font-size:clamp(2.2rem, 6cqw, 5.5rem); font-weight:700; line-height:1.1; text-align:center">Standardization</div>
    </div>
    """)


@app.cell(hide_code=True)
def _(cf, mo):
    from bids import BIDSLayout

    mo.output.append(mo.md("# Parsing and querying datasets"))
    # Fetch recordings and associated data of rat 75 and rat 83.
    bids_root = cf.datasets.fetch_cybis_pereira_2026(
        datasets=["rawdata", "dlc-videos"], subjects=["rat75", "rat83"],
    )
    # fUSI-BIDS is not in the BIDS validator yet: do not validate the file names.
    layout = BIDSLayout(bids_root, derivatives=bids_root / "derivatives/dlc-videos", validate=False)
    # found = layout.get(subject="rat75", session="20220524", extension=".nii.gz")
    found = layout.get(return_type="id", target="UltrafastSamplingFrequency")
    # found = layout.get(UltrafastSamplingFrequency=500.0)
    mo.output.append(found)
    return BIDSLayout, layout


@app.cell(hide_code=True)
def _(Path, cf, layout, mo, plt, viewer_button):
    import cv2

    # One recording and the video of its tracking, in the derivatives: the same entities find the two.
    recording = {"subject": "rat75", "session": "20220523", "acquisition": "slice32"}
    pwd_file = layout.get(**recording, task="openfield", suffix="pwd", extension=".nii.gz")[0]
    video_file = layout.get(**recording, suffix="video", extension=".mp4")[0]
    rat_pwd = cf.load(pwd_file)
    video = cv2.VideoCapture(video_file.path)
    video.set(cv2.CAP_PROP_POS_FRAMES, 3000)  # 60 s after the start, at 50 frames per second
    # The first volume of the recording, next to one picture of the video.
    first_volume = rat_pwd.isel(time=0).fusi.scale.db().fusi.plot.volume(figure=plt.figure(figsize=(6, 3)))
    pictures = mo.hstack([first_volume.figure, mo.image(video.read()[1][..., ::-1], height=230)], align="center")
    # The command that the button runs. The home folder is written as ~: the paths are long,
    # so the text is smaller than in the other code blocks, and a path can break.
    _paths = [path.replace(str(Path.home()), "~") for path in (pwd_file.path, video_file.path)]
    _command = mo.md(f"```bash\nuv run confusius \\\n    {_paths[0]} \\\n    --video {_paths[1]}\n```")
    _command = mo.Html(
        '<div class="fit-code viewer-command" style="font-size: 1.25cqw">'
        "<style>.viewer-command pre, .viewer-command code { white-space: pre-wrap; word-break: break-all }</style>"
        f"{_command.text}</div>"
    )
    rat_viewer = viewer_button(pwd_file.path, "--video", video_file.path)
    mo.vstack(
        [
            mo.md("# Loading a fUSI recording and a video"),
            _command,
            mo.vstack([pictures, rat_viewer], align="center"),
        ]
    )
    return (rat_pwd,)


@app.cell(hide_code=True)
def _(Path, cf, mo, warnings):
    # The `confusius` command, with one more setting: "grid" puts the layers side by side.
    _VIEWER = """
    import sys
    import napari
    from confusius._cli import build_parser, run

    viewer = run(build_parser().parse_args(sys.argv[2:]))
    for layer in viewer.layers:
        if isinstance(layer, napari.layers.Image):
            # A gamma under 1 shows the small vessels next to the large ones.
            layer.gamma = 0.5
    viewer.grid.enabled = sys.argv[1] == "grid"
    napari.run()
    """


    def viewer_button(*arguments, grid=False, **volumes):
        """A button that opens the ConfUSIus viewer, as `confusius ARGUMENTS` does.

        napari needs a running Qt event loop, which the marimo kernel lacks: the viewer
        runs in its own process. Give a volume in memory as a keyword: it is saved to a
        temporary file, and its layer takes the name of the keyword. `grid` puts the
        layers side by side.

        Keep the button in a variable: marimo forgets a button that no variable holds,
        and a click on it then does nothing.
        """
        import sys
        import tempfile
        from subprocess import Popen

        def open_viewer(_):
            # ponytail: the saved volumes stay in the temporary folder of the system.
            folder = Path(tempfile.mkdtemp(prefix="confusius-")) if volumes else None
            paths = [str(folder / f"{name}.nii.gz") for name in volumes]
            with warnings.catch_warnings():
                # The timing and the attributes that NIfTI cannot hold do not matter here.
                warnings.simplefilter("ignore")
                for path, volume in zip(paths, volumes.values()):
                    cf.save(volume, path)
            mode = "grid" if grid else "tabs"
            Popen([sys.executable, "-c", _VIEWER, mode, *paths, *arguments])

        return mo.ui.button(label="Open in the ConfUSIus viewer", on_click=open_viewer)

    return (viewer_button,)


@app.cell(hide_code=True)
def _(Path, mo):
    import time

    # A live page: this slide needs the network.
    mo.vstack(
        [
            # The QR code leads to the page shown below. It sits beside the title
            # and takes no room in the column.
            mo.Html(
                '<div style="position: relative">'
                f'{mo.md("# ConfUSIus dataset collection").text}'
                '<div style="position: absolute; top: 0; right: 0">'
                f'{mo.image(Path("assets/qr-dataset-collection.png"), height="16cqh").text}'
                '</div></div>'
            ),
            mo.Html(
                # The browser keeps this page for days. A new address at each run of the
                # cell makes it load the page as it is now.
                '<iframe src="https://confusius-datasets.s3.amazonaws.com/index.html'
                f'?v={int(time.time())}" '
                'title="ConfUSIus dataset collection" '
                # The height follows the width, so it follows the slide and not the
                # window: the page never makes the slide scroll. The page needs about
                # 510 px of height to show whole.
                'style="width: 100%; aspect-ratio: 2.3; border: 0; border-radius: 8px">'
                '</iframe>'
            ),
        ],
        gap=1,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Standardization · Recap

    <ul>
      <li class="fragment recap-point" data-fragment-index="0"><strong>Shared standards</strong> make data FAIR</li>
      <li class="fragment recap-point" data-fragment-index="1"><strong>fUSI-BIDS:</strong> one way to name and describe fUSI files</li>
      <li class="fragment recap-point" data-fragment-index="2"><strong>Community code:</strong> tested and reused, not rewritten</li>
      <li class="fragment recap-point" data-fragment-index="3"><strong>In practice:</strong> <code>pybids</code> finds the files, ConfUSIus loads them</li>
    </ul>
    """)


@app.cell(hide_code=True)
def _(talk_outline):
    talk_outline("Registration")


@app.cell(hide_code=True)
def _(figures, fragment, mo):
    space_definition_pngs = mo.persistent_cache(figures.render_space_definitions)()

    # The height of a picture. The second limit keeps the three pictures in a narrow slide.
    _SIZE = "min(46cqh, 21cqw)"

    def _space(name, meaning):
        """One space: three by three voxels with their positions in it, above its name."""
        meaning = f"<span style='font-size: 0.75em; opacity: 0.6'>{meaning}</span>"
        picture = mo.image(space_definition_pngs[name], height=_SIZE)
        text = mo.md(f"**{name}**<br>{meaning}")
        return mo.Html(
            f"<div style='display: flex; flex-direction: column; align-items: center'>"
            f"{picture.text}<div style='width: {_SIZE}; text-align: center'>{text.text}</div></div>"
        )

    _voxel = _space("Voxel space", "Array indices")
    _world = _space("World space", "One acquisition (metric)<br>e.g. probe")
    _reference = _space("Reference space", "Shared (metric)<br>e.g. templates, atlases")

    # The slide starts with the voxel space. Key press 1 shows the world space. Key press 2
    # shows the reference space.
    mo.vstack(
        [
            mo.md("# Coordinate spaces"),
            mo.Html(
                "<div style='display: flex; justify-content: center; align-items: start; gap: 2rem'>"
                f"{_voxel.text}{fragment(_world, 0).text}{fragment(_reference, 1).text}</div>"
            ),
        ],
        gap=1,
    )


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
            r"$$(i, j, k)$$",
            r"$$(x_0, y_0, z_0) = S(i, j, k)$$",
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

    # The slide opens on its title alone: the first stop is empty.
    mo.vstack(
        [mo.md("# Voxel to world space"), swap_stops([mo.Html(""), _stop(0), _stop(1)])],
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

    _film, _, _in_world, _ = tower_template_registration
    # The names of the regions, from the top of the tower down, in their colors.
    _names = "<br>".join(
        f"<span style='color: {color}'>{name}</span>"
        for name, color in reversed(eiffel.TOWER_REGIONS.values())
    )

    # The slide starts with the template and its atlas. Key press 1 shows the registration
    # of a volume to the template. Key press 2 shows the atlas in the space of the volume.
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
                    fragment(captioned(_in_world, "Atlas → World space", "54cqh"), 1),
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
    _spacing = {dim: _volume.vd.spacing[dim] / _finer[dim] for dim in "kji"}
    _in_world = tower_atlas_mip.atlas.resample(
        np.linalg.inv(tower_template_registration[3]),
        output_sizes={dim: _volume.sizes[dim] * _finer[dim] for dim in "kji"},
        output_spacing=_spacing,
        output_origin={
            axis: _volume.vd.origin[axis]
            + (_spacing[dim] - _volume.vd.spacing[dim]) / 2
            for axis, dim in zip("zyx", "kji")
        },
        output_direction=_volume.vd.direction,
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
                    "· ITK · ANTs · IcoStudio (no local deformation)</div>"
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


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="font-family:var(--marimo-heading-font); font-size:clamp(1.2rem, 2.5cqw, 2.2rem); font-weight:600; color:var(--primary); margin-bottom:.6rem">Hands-on</div>
      <div role="heading" aria-level="2" style="font-family:var(--marimo-heading-font); font-size:clamp(2.2rem, 6cqw, 5.5rem); font-weight:700; line-height:1.1; text-align:center">Motion correction</div>
    </div>
    """)


@app.cell(hide_code=True)
def _(cf, code_block, fig_data_url, fragment, mo, plt, rat_pwd, viewer_button):
    # 24 seconds where the rat moves. Each volume is registered to the first one.
    excerpt = rat_pwd.isel(time=slice(220, 280)).compute()
    corrected = cf.registration.register_volumewise(
        excerpt, transform="affine", moving_intensity_scaling="sqrt", learning_rate=1.0
    )
    # The coefficient of variation in time, before and after: motion shows at the edges of the vessels.
    _look = {"vmin": 0, "vmax": 0.6, "cmap": "magma"}
    _before = cf.qc.compute_cv(excerpt).fusi.plot.volume(**_look, figure=plt.figure(figsize=(5.5, 2.8)))
    _after = cf.qc.compute_cv(corrected).fusi.plot.volume(**_look, figure=plt.figure(figsize=(5.5, 2.8)))
    # The button opens the two recordings side by side in the ConfUSIus viewer.
    motion_viewer = viewer_button(original=excerpt, corrected=corrected, grid=True)
    # The slide opens on the correction alone.
    _correction = code_block("""
    excerpt = pwd.isel(time=slice(220, 280))
    corrected = cf.registration.register_volumewise(excerpt, transform="affine")
    """)
    _check = code_block("""
    cf.qc.compute_cv(excerpt).fusi.plot.volume()  # variation in time, before
    cf.qc.compute_cv(corrected).fusi.plot.volume()  # and after
    """)
    # One key press adds the check: its code, its two pictures and the button.
    _check = fragment(
        mo.vstack(
            [
                _check,
                mo.vstack(
                    [
                        mo.hstack(
                            [
                                mo.image(fig_data_url(plot.figure, dpi=200), style={"height": "32cqh"})
                                for plot in (_before, _after)
                            ],
                            justify="center",
                        ),
                        motion_viewer,
                    ],
                    align="center",
                ),
            ]
        ),
        0,
        # Two code blocks in a row: without this, the room between them is twice their margin.
        style="margin-top: -7cqh",
    )
    mo.vstack([mo.md("# Motion correction for temporal variability"), _correction, _check])
    return (corrected,)


@app.cell(hide_code=True)
def _(cf, code_block, corrected, fig_data_url, mo, plt):
    # The motion that was found for each volume, and how well each registration ended.
    motion = corrected.attrs["motion_params"]
    with plt.rc_context({"axes.labelsize": 10}):  # four panels: smaller axis labels
        _figure, _ = cf.plotting.plot_motion_diagnostics(motion, figsize=(10, 5.5))
    _code = code_block("""
    motion = corrected.attrs["motion_params"]
    cf.plotting.plot_motion_diagnostics(motion)
    """)
    mo.vstack(
        [
            mo.md("# Motion estimates can be used as confounds"),
            _code,
            mo.image(
                fig_data_url(_figure, dpi=200), style={"max-width": "100%", "max-height": "58cqh"}
            ).center(),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="font-family:var(--marimo-heading-font); font-size:clamp(1.2rem, 2.5cqw, 2.2rem); font-weight:600; color:var(--primary); margin-bottom:.6rem">Hands-on</div>
      <div role="heading" aria-level="2" style="font-family:var(--marimo-heading-font); font-size:clamp(2.2rem, 6cqw, 5.5rem); font-weight:700; line-height:1.1; text-align:center">Session to session</div>
    </div>
    """)


@app.cell(hide_code=True)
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
    return (angio_files,)


@app.cell(hide_code=True)
def _(angio_files, cf, code_block, fig_data_url, mo):
    _angios = [cf.load(file.path).fusi.scale.db().compute() for file in angio_files]
    # These files have two world spaces. The qform is the space of the probe, in millimetres.
    day_1_recording, day_2_recording = [
        angio.vd.apply(angio.vd.affines["world_to_qform"]) for angio in _angios
    ]
    # Red is the first day and cyan the second day. Where they agree, the picture is white.
    _composite = cf.plotting.plot_composite(day_1_recording, day_2_recording, show_titles=False)
    mo.vstack(
        [
            mo.md("# Recording misalignment in the world space"),
            code_block("cf.plotting.plot_composite(day_1_recording, day_2_recording)"),
            mo.image(
                fig_data_url(_composite.figure, dpi=200),
                style={"max-width": "100%", "max-height": "58cqh"},
            ).center(),
        ]
    )
    return day_1_recording, day_2_recording


@app.cell(hide_code=True)
def _(cf, day_1_recording, day_2_recording, mo):
    mo.output.append(mo.md("# Registration of day 2 to day 1"))
    # A rigid transform: one rotation and one translation. Try "translation" or "affine".
    registered, transform, diagnostics = cf.registration.register_volume(
        moving=day_2_recording, fixed=day_1_recording, transform_type="rigid", show_progress=True
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="font-family:var(--marimo-heading-font); font-size:clamp(1.2rem, 2.5cqw, 2.2rem); font-weight:600; color:var(--primary); margin-bottom:.6rem">Hands-on</div>
      <div role="heading" aria-level="2" style="font-family:var(--marimo-heading-font); font-size:clamp(2.2rem, 6cqw, 5.5rem); font-weight:700; line-height:1.1; text-align:center">Template registration</div>
    </div>
    """)


@app.cell(hide_code=True)
def _(cf, code_block, fig_data_url, mo, np):
    # One mouse of the dataset that made the template, imaged in 3D (Pepe, Mariani et al., 2026).
    mouse_root = cf.datasets.fetch_pepe_mariani_2026(
        datasets="rawdata", subjects="cp230509b", acqs="3dscan", datatypes="susi"
    )
    mouse = cf.load(
        mouse_root
        / "sub-cp230509b/ses-1HALOses7/susi"
        / "sub-cp230509b_ses-1HALOses7_acq-3dscan_probe-linear_pwd.nii.gz"
    ).compute()
    # Its y (depth) and z axes point the other way from the template's: flip them.
    mouse = mouse.vd.flip("zy", center=(0, 0, 0))
    _code = code_block("""
    root = cf.datasets.fetch_pepe_mariani_2026(subjects="cp230509b", acqs="3dscan")
    mouse = cf.load(root / "sub-cp230509b/.../..._acq-3dscan_probe-linear_pwd.nii.gz")
    mouse = mouse.vd.flip("zy", center=(0, 0, 0))  # Depth pointed up.
    mouse.fusi.scale.db().fusi.plot.volume(nrows=3)
    """)
    # Nine slices, from one end of the volume to the other.
    _plot = mouse.fusi.scale.db().fusi.plot.volume(
        slice_coords=list(
            np.round(
                np.linspace(float(mouse.z.min()) + 0.4, float(mouse.z.max()) - 0.4, 9),
                1,
            )
        ),
        nrows=3,
        # No axes: the nine slices take all the room of the figure.
        show_axes=False,
        bg_color="none",
        fg_color="#c9d1d9",
    )
    # Less room between the title, the code and the figure than on other slides: the figure is tall.
    mo.vstack(
        [
            mo.md("# A 3D recording of one mouse"),
            _code,
            mo.image(
                fig_data_url(_plot.figure, dpi=200),
                style={"max-width": "100%", "max-height": "51cqh"},
            ).center(),
        ],
        gap=0.3,
    )
    return (mouse,)


@app.cell(hide_code=True)
def _(cf, mo, mouse):
    mo.output.append(mo.md("# Registration to a template"))
    # A power Doppler template of the mouse brain. Its last slices hold artifacts: they are left out.
    template = cf.datasets.fetch_template_pepe_mariani_2026().isel(k=slice(None, -5)).compute()
    # An affine transform can also scale. The square root makes the large vessels count less.
    _, template_to_mouse, _ = cf.registration.register_volume(
        moving=mouse, fixed=template, transform_type="affine", learning_rate="auto",
        moving_intensity_scaling="sqrt", fixed_intensity_scaling="sqrt", show_progress=True,
    )
    return template, template_to_mouse


@app.cell(hide_code=True)
def _(
    cf,
    code_block,
    fig_data_url,
    mo,
    mouse,
    np,
    template,
    template_to_mouse,
):
    # The template knows its transform to the Allen space: chain it with ours.
    allen_to_mouse = template_to_mouse @ np.linalg.inv(
        template.vd.affines["world_to_sform"]
    )
    atlas = cf.datasets.fetch_brainglobe_atlas("allen_mouse_100um")
    # The mouse on the grid of the atlas, with the regions of the atlas outlined.
    in_allen = cf.registration.resample_like(mouse, atlas.annotation, allen_to_mouse)
    _code = code_block("""
    allen_to_mouse = template_to_mouse @ np.linalg.inv(template.vd.affines["world_to_sform"])
    atlas = cf.datasets.fetch_brainglobe_atlas("allen_mouse_100um")
    in_allen = cf.registration.resample_like(mouse, atlas.annotation, allen_to_mouse)
    in_allen.fusi.scale.db().fusi.plot.volume(nrows=3).add_contours(atlas.annotation)
    """)
    _slices = [2.5, 3.4, 4.3, 5.2, 6.1, 7.0, 7.9, 8.8, 9.7]
    _plot = in_allen.fusi.scale.db().fusi.plot.volume(
        slice_coords=_slices,
        nrows=3,
        cmap="gray",
        vmin=-30,
        vmax=0,
        show_colorbar=False,
        # No axes: the nine slices take all the room of the figure.
        show_axes=False,
        bg_color="none",
        fg_color="#c9d1d9",
    )
    _plot.add_contours(atlas.annotation, slice_coords=_slices, linewidths=0.6)
    mo.vstack(
        [
            mo.md("# Atlas regions on the recording"),
            _code,
            mo.image(
                fig_data_url(_plot.figure, dpi=200),
                style={"max-width": "100%", "max-height": "51cqh"},
            ).center(),
        ],
        gap=0.3,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Registration · Recap

    <ul>
      <li class="fragment recap-point" data-fragment-index="0"><strong>Spaces:</strong> voxel → world → reference</li>
      <li class="fragment recap-point" data-fragment-index="1"><strong>Transforms:</strong> translation, rigid, affine, deformation</li>
      <li class="fragment recap-point" data-fragment-index="2"><strong>Motion correction:</strong> every volume on one volume</li>
      <li class="fragment recap-point" data-fragment-index="3"><strong>Templates and atlases:</strong> a common space, with region names</li>
    </ul>
    """)


@app.cell(hide_code=True)
def _(talk_outline):
    talk_outline("Preprocessing")


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # The preprocessing workflow

    <span class="acquisition-cut" hidden></span>

    <div style="display:flex; gap:.45rem; margin:1.2rem 0; font-size:.82em">
      <div style="flex:1; min-width:0; display:grid; align-content:center; gap:.2rem; line-height:1.25; padding:.8rem .35rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:center">
        <strong>Clutter filter</strong><span style="color:#9fb7bc; font-size:.86em">Suppress tissue echoes</span>
      </div>
      <div style="align-self:center; color:#f5c2ca">→</div>
      <div style="flex:1; min-width:0; display:grid; align-content:center; gap:.2rem; line-height:1.25; padding:.8rem .35rem; border:2px dashed #e94b5f; border-radius:12px; background:#111720; text-align:center">
        <strong>Pre-scrubbing</strong><span style="color:#9fb7bc; font-size:.86em">Spike interpolation</span>
      </div>
      <div style="align-self:center; color:#f5c2ca">→</div>
      <div style="flex:1; min-width:0; display:grid; align-content:center; gap:.2rem; line-height:1.25; padding:.8rem .35rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:center">
        <strong>Frequency filter</strong><span style="color:#9fb7bc; font-size:.86em">Drift &amp; physiology</span>
      </div>
      <div style="align-self:center; color:#f5c2ca">→</div>
      <div style="flex:1; min-width:0; display:grid; align-content:center; gap:.2rem; line-height:1.25; padding:.8rem .35rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:center">
        <strong>Scrubbing</strong><span style="color:#9fb7bc; font-size:.86em">Remove spikes</span>
      </div>
      <div style="align-self:center; color:#f5c2ca">→</div>
        <div style="flex:1; min-width:0; display:grid; align-content:center; gap:.2rem; line-height:1.25; padding:.8rem .35rem; border:2px solid #e94b5f; border-radius:12px; background:#111720; text-align:center">
        <strong>Confound regression</strong><span style="color:#9fb7bc; font-size:.86em">Model and remove confounds</span>
      </div>
    </div>

    - **Order matters:** see Lindquist *et al.*, 2019
    - **Context matters:** adapt to task vs. rsFC and awake vs. anaesthetised
    - **Always QC** before and after denoising
    """)


@app.cell(hide_code=True)
def _(fig_png, mo, np, plt):
    _k = np.arange(1, 101)
    # Schematic SVD singular value decay: tissue, blood, and thermal noise regimes.
    _sv = 1.0 * np.exp(-(_k - 1) / 4.0) + 0.045 * np.exp(-(_k - 1) / 18.0) + 0.0022
    _k1, _k2 = 18, 62

    _fig, _ax = plt.subplots(figsize=(5.4, 3.1))
    _ax.set_facecolor("none")
    _ax.semilogy(_k, _sv, color="#3ad9a4", lw=2.0)
    _ax.axvspan(1, _k1, color="#e94b5f", alpha=0.35, label="Tissue (clutter)")
    _ax.axvspan(_k1, _k2, color="#3ad9a4", alpha=0.16, label="Blood (kept)")
    _ax.axvspan(_k2, 100, color="#f0b429", alpha=0.14, label="Noise")
    _ax.axvline(_k1, color="#e94b5f", ls="--", lw=1.2)
    _ax.axvline(_k2, color="#f0b429", ls="--", lw=1.2)
    _ax.set_xlim(1, 100)
    _ax.set_xlabel("Singular value rank", color="#c9d1d9")
    _ax.set_ylabel("Singular value (log)", color="#c9d1d9")
    _ax.tick_params(colors="#9fb7bc")
    for _s in ("bottom", "left"):
        _ax.spines[_s].set_color("#4b5563")
    _ax.spines[["top", "right"]].set_visible(False)
    _ax.legend(frameon=False, fontsize=10, loc="upper right", labelcolor="#f8f9fb")
    _fig.tight_layout()
    _svd_png = fig_png(_fig, dpi=280)

    mo.md(f"""
    # Clutter filtering

    <span class="acquisition-cut topic-start" hidden></span>

    <div style="display:flex; align-items:center; gap:1.2rem; margin:.6rem 0">
      <div style="flex:1.15; min-width:0">
        {mo.image(_svd_png, width="100%", style={"margin": "0", "display": "block"}).text}
        <div style="color:#9fb7bc; font-size:.68em; text-align:center; margin-top:.2rem">Demené et al., 2015; Baranger et al., 2018; Le Meur-Diebolt et al., 2026</div>
      </div>
      <div style="flex:1; min-width:0; display:flex; flex-direction:column; gap:.55rem; font-size:.88em">
        <div style="padding:.6rem .85rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>High-pass (Butterworth)</strong><br>Velocity cutoff; fails alone in awake fUSI.
        </div>
        <div style="padding:.6rem .85rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Static SVD</strong><br>Fixed rank cutoff for all frames.
        </div>
        <div style="padding:.6rem .85rem; border:1px solid #e94b5f; border-radius:12px; background:#111720">
          <strong>Adaptive SVD</strong><br>Per-frame cutoff (e.g. constant energy); best for motion.
        </div>
      </div>
    </div>
    """)


@app.cell(hide_code=True)
def _(IQ_MAPS_PATH, cf, mo):
    # Precomputed by `just iq-maps`: about 15 min of SVDs, too slow to run in the deck.
    if not IQ_MAPS_PATH.exists():
        raise FileNotFoundError(f"{IQ_MAPS_PATH} is missing: run `just iq-maps` first.")
    iq_maps = cf.load(IQ_MAPS_PATH).compute()

    iq_measure = mo.ui.dropdown(
        ["B-mode", "Power Doppler", "Blood velocity", "Tissue velocity"],
        value="Power Doppler",
        label="Measure",
    )
    svd_cutoff = mo.ui.slider(0, 150, value=40, show_value=True, label="SVD cutoff")
    return iq_maps, iq_measure, svd_cutoff


@app.cell(hide_code=True)
def _(code_block, fig_data_url, iq_maps, iq_measure, mo, svd_cutoff):
    _bmode = iq_measure.value == "B-mode"
    _map = iq_maps.sel(measure=iq_measure.value, cutoff=svd_cutoff.value)
    match iq_measure.value:
        case "B-mode":
            _style = dict(cmap="gray", vmin=-60, vmax=0, cbar_label="dB")
        case "Power Doppler":
            _style = dict(cmap="gray", vmax=0, cbar_label="dB")
        case "Blood velocity":
            # Symmetric limits keep zero velocity at the centre of the colormap.
            _vmax = float(abs(_map).max())
            _style = dict(cmap="coolwarm", vmin=-_vmax, vmax=_vmax, cbar_label="mm/s")
        case "Tissue velocity":
            _style = dict(cmap="inferno", vmin=0, vmax=5, cbar_label="µm/s")

    _plot = _map.fusi.plot.volume(
        slice_mode="z", show_titles=False, bg_color="none", **_style
    )
    _controls = [iq_measure] if _bmode else [iq_measure, svd_cutoff]
    # The call for the map on screen, with the cutoff of the slider.
    _k = svd_cutoff.value
    _call = {
        "B-mode": "bmode = iq.fusi.iq.process_to_bmode()",
        "Power Doppler": f"power_doppler = iq.fusi.iq.process_to_power_doppler(low_cutoff={_k})",
        "Blood velocity": f"blood_velocity = iq.fusi.iq.process_to_axial_velocity(low_cutoff={_k})",
        "Tissue velocity": "tissue_velocity = iq.fusi.iq.process_to_axial_velocity("
        + (f"high_cutoff={_k})" if _k else ")"),
    }[iq_measure.value]
    # A fixed canvas and fixed axes: a tight bounding box, or constrained layout,
    # moves the map whenever the colorbar labels change width.
    _plot.figure.set_layout_engine("none")
    _map_ax, _cbar_ax = _plot.figure.axes
    # The axes box matches the 8 mm x 6 mm map, so little of the canvas is empty.
    _plot.figure.set_size_inches(7.2, 4)
    _map_ax.set_position([0.115, 0.14, 0.607, 0.82])
    _cbar_ax.set_position([0.75, 0.14, 0.024, 0.82])
    _png = fig_data_url(_plot.figure)
    mo.vstack(
        [
            # Within the preprocessing section: cut to the next slide, no slide animation.
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            code_block(
                "iq = cf.datasets.fetch_sample_beamformed_iq().isel(time=slice(0, 9000))\n"
                + _call
            ),
            # The map is capped by its column width and the slide height, keeping its
            # aspect ratio.
            mo.hstack(
                [
                    mo.vstack(_controls),
                    mo.image(_png, style={"max-width": "100%", "max-height": "60cqh"}),
                ],
                widths=(1, 2),
                align="center",
            ),
        ]
    )


@app.cell(hide_code=True)
def _(fig_png, mo, np, plt):
    _rng = np.random.default_rng(7)
    _fs = 2.5
    _freqs = np.linspace(0.0, _fs / 2, 260)
    # 1/f-like decay up to ~1.12 Hz, low-frequency neural bump (0.01-0.1 Hz), and 2 physiological spikes.
    _base = (
        85.0
        / (1.0 + (_freqs / 0.12) ** 1.35)
        * np.clip(1.0 - 0.15 * (_freqs / 1.12), 0.15, 1.0)
    )
    _drift = 110.0 * np.exp(-0.5 * (_freqs / 0.0045) ** 2)
    _neural = 55.0 * np.exp(-0.5 * ((_freqs - 0.048) / 0.024) ** 2)
    _spikes = 135.0 * np.exp(-0.5 * ((_freqs - 0.65) / 0.007) ** 2) + 105.0 * np.exp(
        -0.5 * ((_freqs - 1.08) / 0.007) ** 2
    )
    _mag = (_base + _drift + _neural) * _rng.uniform(0.88, 1.12, len(_freqs)) + _spikes

    _fig, _ax = plt.subplots(figsize=(5.4, 3.1))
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
    _ax.legend(frameon=False, fontsize=10, loc="upper right", labelcolor="#f8f9fb")
    _fig.tight_layout()
    _spec_png = fig_png(_fig, dpi=280)

    mo.md(f"""
    # Frequency filtering

    <span class="acquisition-cut topic-start" hidden></span>

    <div style="display:flex; align-items:center; gap:1.2rem; margin:.6rem 0">
      <div style="flex:1.15; min-width:0">{mo.image(_spec_png, width="100%", style={"margin": "0", "display": "block"}).text}</div>
      <div style="flex:1; min-width:0; display:flex; flex-direction:column; gap:.55rem; font-size:.88em">
        <div style="padding:.6rem .85rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>High-pass (~0.01 Hz)</strong><br>Removes slow trends (injection, probe temperature, drift).
        </div>
        <div style="padding:.6rem .85rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Low-pass (~0.1 Hz)</strong><br>Common in rsFC: assumes neural blood dynamics lie in this band.
        </div>
        <div style="padding:.6rem .85rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Watch out</strong><br>Phase distortion · task frequencies · edge effects.
        </div>
      </div>
    </div>
    """)


@app.cell(hide_code=True)
def _(cf, data_url, figures, mo, np, pwd, warnings):
    # Filtering needs a regular time grid, but one frame of this recording comes 85 ms
    # late. Resampling warns that it uses the median step, which is what we want here.
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        pwd_uniform = cf.timing.resample_to_uniform_time(pwd).compute()

    # 0 means no high-pass and the top step, just below Nyquist (1.67 Hz), no low-pass.
    filter_steps = [0, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 1.6]
    # Its own value display breaks on uneven steps: the slide writes the band out.
    filter_band = mo.ui.range_slider(
        steps=filter_steps, value=[0, filter_steps[-1]], label="Band"
    )

    def band_cutoffs(low, high):
        """Butterworth cutoffs for a band of the slider, leaving open sides out."""
        cutoffs = {}
        if low > 0:
            cutoffs["low_cutoff"] = low
        if high < filter_steps[-1]:
            cutoffs["high_cutoff"] = high
        return cutoffs

    def band_filter(low, high):
        """Filter the recording to a band of the slider."""
        cutoffs = band_cutoffs(low, high)
        if not cutoffs:
            return pwd_uniform
        return cf.signal.filter_butterworth(pwd_uniform, **cutoffs)

    def pwd_spectrum(signals):
        """Mean power spectrum of every voxel, in units of the raw mean signal."""
        values = (signals - signals.mean("time")) / pwd_uniform.mean("time")
        values = values.values.reshape(values.sizes["time"], -1)
        return (np.abs(np.fft.rfft(values, axis=0)) ** 2).mean(axis=1)

    # The anatomy beside the films: Allen regions on this recording's voxels. It stays
    # out of the films, whose lossy encoding would smear its thin colored outlines.
    allen_labels = figures.coarse_allen_labels(figures.register_to_allen()[1])
    filter_anatomy = data_url(figures.render_filter_anatomy(pwd_uniform, allen_labels))

    with mo.persistent_cache("filter_films"):
        # Every band the slider can pick, so switching is instant: encoding one film
        # takes 1-2 s.
        filter_films = {
            (low, high): data_url(
                figures.render_filter_film(pwd_uniform, band_filter(low, high)),
                "webp",
            )
            for low in filter_steps
            for high in filter_steps
            if low < high
        }
    return (
        allen_labels,
        band_cutoffs,
        band_filter,
        filter_anatomy,
        filter_band,
        filter_films,
        filter_steps,
        pwd_spectrum,
        pwd_uniform,
    )


@app.cell(hide_code=True)
def _(
    band_cutoffs,
    band_filter,
    code_block,
    fig_data_url,
    figures,
    filter_anatomy,
    filter_band,
    filter_films,
    filter_steps,
    mo,
    np,
    plt,
    pwd_spectrum,
    pwd_uniform,
    row,
):
    _low, _high = filter_band.value
    _args = "".join(
        f", {key}={value:g}" for key, value in band_cutoffs(_low, _high).items()
    )
    _code = code_block(f"filtered = cf.signal.filter_butterworth(\n    pwd{_args}\n)")

    if _low >= _high:
        _result = mo.callout(
            mo.md("Pick a band whose low edge is below its high edge.")
        )
    else:
        _freqs = np.fft.rfftfreq(pwd_uniform.sizes["time"], 0.3)[1:]
        _raw = pwd_spectrum(pwd_uniform)[1:]
        _kept = pwd_spectrum(band_filter(_low, _high))[1:]

        # Fixed axes and limits, so the figure does not move between bands.
        # The axes span the film's panels, so both line up when shown at the same height.
        _height = figures.film_height(pwd_uniform)
        _fig, _ax = plt.subplots(figsize=(9, 4.2))
        _fig.subplots_adjust(
            left=0.11,
            right=0.97,
            bottom=figures.FILM_FOOTER / _height,
            top=1 - figures.FILM_HEADER / _height,
        )
        _ax.set_facecolor("none")
        _ax.loglog(_freqs, _raw, color="#9fb7bc", lw=1, label="Raw")
        _ax.loglog(_freqs, _kept, color="#3ad9a4", lw=1.5, label="Filtered")
        _cutoffs = band_cutoffs(_low, _high)
        _ax.axvspan(
            _cutoffs.get("low_cutoff", _freqs[0]),
            _cutoffs.get("high_cutoff", _freqs[-1]),
            color="#3ad9a4",
            alpha=0.12,
        )
        _ax.set(
            xlim=(_freqs[0], _freqs[-1]),
            ylim=(_raw.min() / 30, _raw.max() * 2),
            xlabel="Frequency (Hz)",
            ylabel="Power",
        )
        _ax.spines[["top", "right"]].set_visible(False)
        _ax.legend(frameon=False, loc="lower left")

        # The same height for all keeps them aligned: as tall as the slide allows,
        # unless the row, about 4.2 times as wide as it is tall, would overflow its width.
        # align-self: in a column, an image would otherwise stretch to the column width
        # and lose its aspect ratio.
        _size = {"height": "min(50cqh, 20cqw)", "align-self": "center"}
        # The anatomy and the film are at the recording's resolution: enlarge them with
        # nearest-neighbour, so each voxel stays a crisp block.
        _pixelated = _size | {"image-rendering": "pixelated"}

        def _panel(title, image):
            return mo.vstack([mo.md(f"**{title}**").center(), image], gap=0.2)

        # row keeps each panel at its own width: mo.hstack would split the width evenly
        # and squash the wide spectrum. The anatomy and the film sit close, as a pair.
        _result = row(
            [
                _panel("Spectrum", mo.image(fig_data_url(_fig, dpi=280), style=_size)),
                row(
                    [
                        _panel("Anatomy", mo.image(filter_anatomy, style=_pixelated)),
                        _panel(
                            "Filtered",
                            mo.image(filter_films[_low, _high], style=_pixelated),
                        ),
                    ],
                    gap=0.4,
                ),
            ],
            gap=1.5,
        )

    _top = "Nyquist" if _high == filter_steps[-1] else f"{_high:g} Hz"
    _band = mo.md(f"{_low:g} Hz – {_top}")
    mo.vstack(
        [
            # Within the preprocessing section: cut to the next slide, no slide animation.
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            _code,
            mo.hstack([filter_band, _band], justify="start"),
            _result,
        ]
    )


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

    _fig, _ax = plt.subplots(figsize=(5.4, 3.1))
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
    _ax.legend(frameon=False, fontsize=10, loc="upper left", labelcolor="#f8f9fb")
    _fig.tight_layout()
    _reg_png = fig_png(_fig, dpi=280)

    mo.md(f"""
    # Confound regression

    <span class="acquisition-cut topic-start" hidden></span>

    <div style="display:flex; align-items:center; gap:1.2rem; margin:.6rem 0">
      <div style="flex:1.15; min-width:0">{mo.image(_reg_png, width="100%", style={"margin": "0", "display": "block"}).text}<div style="color:#9fb7bc; font-size:.68em; text-align:center; margin-top:.2rem">Behzadi et al., 2007; Le Meur-Diebolt et al., 2026</div></div>
      <div style="flex:1; min-width:0; display:flex; flex-direction:column; gap:.55rem; font-size:.88em">
        <div style="padding:.6rem .85rem; border:1px solid #e94b5f; border-radius:12px; background:#111720">
          <strong>Assumption</strong><br>Signal = neural activity + <b>confounds</b>.
        </div>
        <div style="padding:.6rem .85rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>External signals</strong><br>Physiology (heart, breathing) · speed · motion params.
        </div>
        <div style="padding:.6rem .85rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Data-driven</strong><br>Global signal · CompCor · CCA.
        </div>
      </div>
    </div>
    """)


@app.cell(hide_code=True)
def _(allen_labels, mo):
    # Allen labels are 0 outside the brain.
    brain_mask = allen_labels > 0
    # Fiber tracts (1009) and ventricles (73) hold no neurons: what fluctuates there is
    # noise.
    noise_mask = allen_labels.isin([1009, 73])
    confound_method = mo.ui.dropdown(
        ["None", "Global signal", "aCompCor"],
        value="None",
        label="Confounds",
    )
    confound_components = mo.ui.slider(
        1, 10, value=5, show_value=True, label="aCompCor components"
    )
    return brain_mask, confound_components, confound_method, noise_mask


@app.cell(hide_code=True)
def _(
    brain_mask,
    cf,
    code_block,
    confound_components,
    confound_method,
    fig_data_url,
    mo,
    noise_mask,
    np,
    plt,
    pwd_uniform,
):
    _n = confound_components.value
    match confound_method.value:
        case "None":
            _confounds, _voxels = None, None
            _call = ""
        case "Global signal":
            _confounds = pwd_uniform.where(brain_mask).mean(["k", "j", "i"])
            _voxels = brain_mask
            _call = 'confounds = pwd.where(brain_mask).mean(["k", "j", "i"])\n'
        case "aCompCor":
            _confounds = cf.signal.compute_compcor_confounds(
                pwd_uniform, noise_mask=noise_mask, n_components=_n
            )
            _voxels = noise_mask
            _call = (
                "confounds = cf.signal.compute_compcor_confounds(\n"
                f"    pwd, noise_mask=noise_mask, n_components={_n}\n)\n"
            )
    if _confounds is None:
        _clean = pwd_uniform
        # Nothing to regress: no code to show.
        _code = mo.md("")
    else:
        _clean = cf.signal.regress_confounds(pwd_uniform, _confounds)
        _call += "clean = cf.signal.regress_confounds(pwd, confounds)"
        _code = code_block(_call)

    # Fixed axes, so the figure does not move between methods.
    _fig = plt.figure(figsize=(11, 4.4))
    _fig.set_layout_engine("none")
    _anatomy = _fig.add_axes([0.0, 0.17, 0.3, 0.75])
    # The image keeps its aspect: sit it at the bottom of its box, level with the carpet.
    _anatomy.set_anchor("SE")
    _traces = _fig.add_axes([0.36, 0.74, 0.62, 0.18])
    _carpet = _fig.add_axes([0.36, 0.17, 0.62, 0.5])

    # Voxels are about twice as wide as they are tall.
    _mean = pwd_uniform.mean("time").isel(k=0).fusi.scale.db()
    # Nearest: matplotlib smooths images it enlarges less than 3 times.
    _anatomy.imshow(
        _mean,
        cmap="gray",
        aspect=0.5,
        vmin=float(np.percentile(_mean, 1)),
        interpolation="nearest",
    )
    if _voxels is not None:
        _overlay = np.zeros((*_mean.shape, 4))
        _overlay[_voxels.isel(k=0).values] = (0.91, 0.29, 0.37, 0.6)
        _anatomy.imshow(_overlay, aspect=0.5, interpolation="nearest")
    _anatomy.set_axis_off()
    _anatomy.set_title("Confound voxels", loc="left")

    _traces.set_title("Confounds", loc="left")
    _traces.set_axis_off()
    if _confounds is not None:
        _series = _confounds.values.reshape(_confounds.sizes["time"], -1)
        _series = (_series - _series.mean(0)) / _series.std(0)
        # One row per confound, top to bottom.
        _traces.plot(
            _confounds.time,
            _series - 4 * np.arange(_series.shape[1]),
            color="#e94b5f",
            lw=0.8,
        )

    cf.plotting.plot_carpet(
        _clean,
        mask=brain_mask,
        detrend_order=1,
        vmin=-2,
        vmax=2,
        ax=_carpet,
        bg_color="none",
        fg_color="#c9d1d9",
    )
    # The carpet's colorbar would squeeze it: z-scores from -2 to 2 need no legend.
    for _extra in _fig.axes[3:]:
        _extra.remove()
    _carpet.set_position([0.36, 0.17, 0.62, 0.5])
    _traces.set_xlim(_carpet.get_xlim())

    # 280 dpi: sharp at full slide width on high-DPI screens, for about 1 MB.
    mo.vstack(
        [
            # Within the preprocessing section: cut to the next slide, no slide animation.
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            _code,
            mo.hstack(
                [confound_method]
                + (
                    [confound_components] if confound_method.value == "aCompCor" else []
                ),
                justify="start",
            ),
            mo.image(
                fig_data_url(_fig, dpi=280),
                style={"max-width": "100%", "max-height": "55cqh"},
            ).center(),
        ]
    )


@app.cell(hide_code=True)
def _(fig_png, mo, np, plt):
    _rng = np.random.default_rng(42)
    _t = np.linspace(0, 120, 300)
    _sig = 3.0 * np.sin(2 * np.pi * 0.03 * _t) + _rng.normal(0, 2.0, len(_t))
    for _center, _amp in ((32, 34), (78, 42), (83, 28)):
        _sig += _amp * np.exp(-0.5 * ((_t - _center) / 1.4) ** 2)
    _thresh = 15.0
    _bad = _sig > _thresh

    _fig, _ax = plt.subplots(figsize=(5.4, 3.1))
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
    _ax.legend(frameon=False, fontsize=10, loc="upper left", labelcolor="#f8f9fb")
    _fig.tight_layout()
    _scrub_png = fig_png(_fig, dpi=280)

    mo.md(f"""
    # Scrubbing

    <span class="acquisition-cut topic-start" hidden></span>

    <div style="display:flex; align-items:center; gap:1.2rem; margin:.6rem 0">
      <div style="flex:1.15; min-width:0">{mo.image(_scrub_png, width="100%", style={"margin": "0", "display": "block"}).text}<div style="color:#9fb7bc; font-size:.68em; text-align:center; margin-top:.2rem">Power et al., 2012; Afyouni &amp; Nichols, 2018; Le Meur-Diebolt et al., 2026</div></div>
      <div style="flex:1; min-width:0; display:flex; flex-direction:column; gap:.55rem; font-size:.88em">
        <div style="padding:.6rem .85rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Last-resort censoring</strong><br>Drop frames with residual motion spikes.
        </div>
        <div style="padding:.6rem .85rem; border:1px solid #2b3548; border-radius:12px; background:#111720">
          <strong>Detection metrics</strong><br>rDVARS · global signal · FD · tissue velocity.
        </div>
        <div style="padding:.6rem .85rem; border:1px solid #e94b5f; border-radius:12px; background:#111720">
          <strong>Often optional</strong><br>Optimized denoising lets you keep more data.
        </div>
      </div>
    </div>
    """)


@app.cell(hide_code=True)
def _(Path, cf, data_url, io, mo, np, plt):
    # A freely moving rat in an open field: unlike the head-fixed mouse, it has real
    # motion spikes.
    _root = Path(
        cf.datasets.fetch_cybis_pereira_2026(
            datasets="rawdata",
            subjects="rat75",
            sessions="20220523",
            acqs="slice32",
            datatypes="fusi",
            print_citation=False,
        )
    )
    moving_pwd = cf.load(
        _root
        / "sub-rat75/ses-20220523/fusi"
        / "sub-rat75_ses-20220523_task-openfield_acq-slice32_pwd.nii.gz"
    ).compute()
    moving_rdvars = cf.qc.compute_dvars(moving_pwd)
    scrub_thresholds = np.round(np.arange(1.2, 3.41, 0.1), 1).tolist()
    # Debounced: each figure is about 1.4 MB, too much to send for every value passed
    # while dragging.
    scrub_threshold = mo.ui.slider(
        steps=scrub_thresholds,
        value=2.0,
        show_value=True,
        debounce=True,
        label="rDVARS threshold",
    )

    def scrub_keep(threshold):
        """Frames to keep. The first frame has no rDVARS (NaN): it is dropped."""
        return moving_rdvars <= threshold

    with mo.persistent_cache("scrub_figures"):
        # Every threshold the slider can pick, so switching is instant: drawing the
        # carpet and saving one figure take about 2 s. The carpet does not depend on
        # the threshold: draw it once, and redraw only the censored frames.
        _fig = plt.figure(figsize=(11, 4.4))
        _fig.set_layout_engine("none")
        _trace = _fig.add_axes([0.08, 0.72, 0.9, 0.22])
        _carpet = _fig.add_axes([0.08, 0.17, 0.9, 0.5])
        _trace.set_facecolor("none")
        _trace.plot(moving_rdvars.time, moving_rdvars, color="#9fb7bc", lw=0.6)
        _trace.set_ylim(0.6, 3.5)
        _trace.set_ylabel("rDVARS")
        _trace.set_xticks([])
        _trace.spines[["top", "right", "bottom"]].set_visible(False)
        cf.plotting.plot_carpet(
            moving_pwd,
            detrend_order=1,
            # By default, it keeps only every 4th frame of this recording, which would
            # hide most one-frame spikes.
            decimation_threshold=None,
            vmin=-2,
            vmax=2,
            ax=_carpet,
            bg_color="none",
            fg_color="#c9d1d9",
        )
        # The carpet's colorbar would squeeze it: z-scores from -2 to 2 need no legend.
        for _extra in _fig.axes[2:]:
            _extra.remove()
        _carpet.set_position([0.08, 0.17, 0.9, 0.5])
        _trace.set_xlim(_carpet.get_xlim())

        scrub_figures = {}
        for _threshold in scrub_thresholds:
            _censored = moving_rdvars.time[~scrub_keep(_threshold)].values
            _marks = [
                _trace.axhline(_threshold, color="#f5c2ca", ls="--", lw=1),
                *_trace.plot(
                    _censored,
                    moving_rdvars.sel(time=_censored),
                    "o",
                    color="#e94b5f",
                    ms=3,
                ),
                _carpet.vlines(
                    _censored, *_carpet.get_ylim(), color="#e94b5f", lw=1, alpha=0.8
                ),
            ]
            _trace.set_title(
                f"{len(_censored)} of {moving_rdvars.sizes['time']} frames censored "
                f"({len(_censored) / moving_rdvars.sizes['time']:.1%})",
                loc="left",
            )
            _buffer = io.BytesIO()
            # 280 dpi: sharp at full slide width on high-DPI screens. Lossless WebP: the
            # same pixels as a PNG, at half the size, so the slider responds faster.
            _fig.savefig(_buffer, format="webp", dpi=280, pil_kwargs={"lossless": True})
            scrub_figures[_threshold] = data_url(_buffer.getvalue(), "webp")
            for _mark in _marks:
                _mark.remove()
        plt.close(_fig)
    return scrub_figures, scrub_threshold


@app.cell(hide_code=True)
def _(code_block, mo, scrub_figures, scrub_threshold):
    _code = code_block(
        "rdvars = cf.qc.compute_dvars(pwd)\n"
        f"keep = rdvars <= {scrub_threshold.value:g}\n"
        "scrubbed = cf.signal.censor_samples(pwd, keep)"
    )
    mo.vstack(
        [
            # Within the preprocessing section: cut to the next slide, no slide animation.
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            _code,
            scrub_threshold,
            mo.image(
                scrub_figures[scrub_threshold.value],
                style={"max-width": "100%", "max-height": "55cqh"},
            ).center(),
        ]
    )


@app.cell(hide_code=True)
def _(code_block, mo):
    _clean = code_block(
        "clean = cf.signal.clean(\n"
        "    pwd, low_cutoff=0.01, confounds=confounds, sample_mask=keep\n"
        ")"
    )
    # The code block is not in the markdown: mo.md would join its lines.
    _recap = mo.md("""
    # Preprocessing · Recap

    <ul>
      <li class="fragment recap-point" data-fragment-index="0"><strong>Clutter filter:</strong> keep blood, remove tissue echoes (<code>cf.iq</code>)</li>
      <li class="fragment recap-point" data-fragment-index="1"><strong>Frequency filter:</strong> remove drifts and physiology</li>
      <li class="fragment recap-point" data-fragment-index="2"><strong>Confound regression:</strong> remove motion and shared noise</li>
      <li class="fragment recap-point" data-fragment-index="3"><strong>Scrubbing:</strong> drop the frames still corrupted</li>
      <li class="fragment recap-point" data-fragment-index="4"><strong>In ConfUSIus:</strong> one step at a time in <code>cf.signal</code>, or all in order:</li>
    </ul>
    """)
    _code = mo.Html(
        f'<div class="fragment recap-point" data-fragment-index="4">{_clean.text}</div>'
    )
    # Every reference of the section, shown from the start. Outside the markdown, the
    # text is smaller: at 1em, it is as large as the other slides' references.
    _references = mo.Html(
        '<div style="color:#9fb7bc; font-size:1em; margin-top:1rem">'
        "Afyouni &amp; Nichols, 2018; Baranger et al., 2018; Behzadi et al., 2007;"
        " Demené et al., 2015; Le Meur-Diebolt et al., 2026; Lindquist et al., 2019;"
        " Power et al., 2012</div>"
    )
    mo.vstack([_recap, _code, _references])


@app.cell(hide_code=True)
def _():
    return


@app.cell(hide_code=True)
def _(talk_outline):
    talk_outline("Analysis in practice")


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="font-family:var(--marimo-heading-font); font-size:clamp(1.2rem, 2.5cqw, 2.2rem); font-weight:600; color:var(--primary); margin-bottom:.6rem">Hands-on</div>
      <div role="heading" aria-level="2" style="font-family:var(--marimo-heading-font); font-size:clamp(2.2rem, 6cqw, 5.5rem); font-weight:700; line-height:1.1; text-align:center">Data exploration</div>
    </div>
    """)


@app.cell(hide_code=True)
def _(cf, code_block, mo):
    data_dir = cf.datasets.fetch_nunez_elizalde_2022(
        subjects="CR022", sessions="20201007", tasks="spontaneous", acqs="slice02"
    )
    pwd = cf.load(
        data_dir
        / "sub-CR022/ses-20201007/fusi"
        / "sub-CR022_ses-20201007_task-spontaneous_acq-slice02_pwd.nii.gz"
    )
    mo.vstack(
        [
            mo.md("# Exploring your recordings"),
            code_block("""
    import confusius as cf

    data_dir = cf.datasets.fetch_nunez_elizalde_2022(
        subjects="CR022", sessions="20201007", tasks="spontaneous", acqs="slice02"
    )
    pwd = cf.load(
        data_dir
        / "sub-CR022/ses-20201007/fusi"
        / "sub-CR022_ses-20201007_task-spontaneous_acq-slice02_pwd.nii.gz"
    )
    """),
            pwd,
        ]
    )
    return data_dir, pwd


@app.cell(hide_code=True)
def _(code_block, mo, open_gui, pwd):
    mean_image = pwd.mean("time").fusi.scale.db().fusi.plot.volume()
    carpet, _ = pwd.fusi.plot.carpet(bg_color="none")
    plots = mo.hstack([mean_image.figure, carpet], widths=(1, 1.25))
    mo.vstack(
        [
            code_block(
                'mean_image = pwd.mean("time").fusi.scale.db().fusi.plot.volume()\n'
                "carpet, _ = pwd.fusi.plot.carpet()"
            ),
            plots,
            open_gui,
        ]
    )


@app.cell(hide_code=True)
def _(data_dir, mo, pwd):
    import subprocess
    import sys

    # napari needs a running Qt event loop, which the marimo kernel lacks: in the kernel
    # the window stays black. Run the viewer in its own Python process instead. The
    # ConfUSIus calls mirror what the `confusius` command does (confusius._cli.run).
    viewer_script = f"""
    import confusius as cf
    import napari
    from confusius._napari import ConfUSIusWidget

    viewer, layers = cf.load({str(data_dir / "sub-CR022/ses-20201007/fusi" / (pwd.name + ".nii.gz"))!r}).compute().fusi.plot(gamma=0.4)
    layers[0].reset_contrast_limits()
    widget = ConfUSIusWidget(viewer)
    viewer.window.add_dock_widget(widget, name="ConfUSIus")
    next(button for button, icon in widget._accordion_btns if icon == "chart-line").click()
    widget._accordion_panels["Signals"].show_plot()
    napari.run()
    """
    open_gui = mo.ui.button(
        label="Open in the ConfUSIus GUI",
        on_click=lambda _: subprocess.Popen([sys.executable, "-c", viewer_script]),
    )
    return (open_gui,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="font-family:var(--marimo-heading-font); font-size:clamp(1.2rem, 2.5cqw, 2.2rem); font-weight:600; color:var(--primary); margin-bottom:.6rem">Hands-on</div>
      <div role="heading" aria-level="2" style="font-family:var(--marimo-heading-font); font-size:clamp(2.2rem, 6cqw, 5.5rem); font-weight:700; line-height:1.1; text-align:center">Task-evoked activity</div>
    </div>
    """)


@app.cell(hide_code=True)
def _(FirstLevelModel, human_glm, mo):
    # Rabut et al. (2024), Fig. 4D: preprocessing takes about 15 s, so it is cached.
    human_pwd, human_task = human_glm.load_recording()
    human_scaled = mo.persistent_cache(human_glm.preprocess)(human_pwd, human_task)
    human_events = human_glm.task_events(human_task)
    human_model = FirstLevelModel(
        hrf_model=human_glm.HUMAN_FUSI_HRF,
        noise_model="ols",
        drift_model="cosine",
        low_cutoff=0.002,
    )
    human_model.fit(human_scaled, events=human_events)
    human_z = human_model.compute_contrast("task")
    human_mean_db = human_pwd.mean("time").fusi.scale.db()
    human_top = mo.ui.slider(
        1, 20, value=5, show_value=True, debounce=True, label="Top % of voxels"
    )

    def shade_task(ax):
        """Shade the task blocks on a time axis."""
        for _event in human_events.itertuples():
            ax.axvspan(
                _event.onset,
                _event.onset + _event.duration,
                color="#3ad9a4",
                alpha=0.15,
            )

    return (
        human_mean_db,
        human_model,
        human_scaled,
        human_top,
        human_z,
        shade_task,
    )


@app.cell(hide_code=True)
def _(code_block, fig_data_url, human_mean_db, mo):
    _code = code_block("""
    with h5py.File("S2R1.mat") as mat:
        doppler, timestamps = mat["dop"][()], mat["timestamps"][0]
        wavelength = mat["UF/Lambda"][0, 0]
    pwd = cf.create_voxeldata(
        doppler, dims=("time", "i", "j"), time=timestamps,
        spacing=(1.0, wavelength, 0.3),
    )
    """)
    _plot = human_mean_db.fusi.plot.volume(
        cbar_label="Power Doppler (dB)", bg_color="none", fg_color="#c9d1d9"
    )
    mo.vstack(
        [
            mo.md("# A human task GLM"),
            mo.Html('<span class="acquisition-cut topic-start" hidden></span>'),
            _code,
            # The image is wide: below the code, it can be much larger than beside it.
            mo.image(
                fig_data_url(_plot.figure, dpi=280), style={"height": "40cqh"}
            ).center(),
            mo.md(
                "<span style='font-size: 0.8em'>Data: [Rabut *et al.*, 2024]"
                "(https://doi.org/10.1126/scitranslmed.adj3143)</span>"
            ).center(),
        ]
    )


@app.cell(hide_code=True)
def _(code_block, fig_data_url, human_scaled, mo, plt, shade_task):
    _code = code_block("""
    registered = pwd.fusi.register.volumewise(learning_rate=1.0)
    smoothed = cf.spatial.smooth_volume(registered, fwhm=0.471)
    filtered = smoothed.rolling(time=6, min_periods=1).mean()
    scaled = 100 * filtered / filtered.where(task == 0).mean("time")
    """)
    _fig, _ax = plt.subplots(figsize=(10, 3.4))
    _ax.set_facecolor("none")
    shade_task(_ax)
    _ax.plot(human_scaled.time, human_scaled.mean(("k", "j", "i")), color="#9fb7bc")
    _ax.set(xlabel="Time (s)", ylabel="Whole plane (% of rest)")
    _ax.spines[["top", "right"]].set_visible(False)
    _fig.tight_layout()
    mo.vstack(
        [
            mo.md("# Preprocessing"),
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            _code,
            mo.image(
                fig_data_url(_fig, dpi=280),
                style={"max-width": "100%", "max-height": "48cqh"},
            ).center(),
        ]
    )


@app.cell(hide_code=True)
def _(cf, code_block, fig_data_url, human_model, mo, plt, row):
    _code = code_block("""
    model = FirstLevelModel(
        hrf_model=human_fusi_hrf,
        noise_model="ols",
        drift_model="cosine",
        low_cutoff=0.002,
    )
    model.fit(scaled, events=events)
    """)
    _notes = mo.md(
        "- `human_fusi_hrf`: the single-gamma HRF of the paper.\n"
        "- `events`: onset and duration of each task block."
    )
    _fig, _ax = plt.subplots(figsize=(4, 5))
    cf.plotting.plot_design_matrix(
        human_model.design_matrices_[0], bg_color="none", fg_color="#c9d1d9", ax=_ax
    )
    _fig.tight_layout()
    mo.vstack(
        [
            mo.md("# Design matrix"),
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            # row keeps each item at its own width: in mo.hstack, the code would leave
            # the figure a narrow column.
            row(
                [
                    mo.vstack([_code, _notes]),
                    mo.image(fig_data_url(_fig, dpi=280), style={"height": "55cqh"}),
                ],
                gap=2,
            ),
        ]
    )


@app.cell(hide_code=True)
def _(
    code_block,
    fig_data_url,
    human_mean_db,
    human_scaled,
    human_top,
    human_z,
    mo,
    plt,
    shade_task,
):
    _threshold = float(human_z.quantile(1 - human_top.value / 100))
    _active = human_z > _threshold
    _code = code_block(f"""
    z_map = model.compute_contrast("task")
    z_map.fusi.plot.stat_map(
        bg_volume=mean_db, threshold=z_map.quantile({1 - human_top.value / 100:.2f})
    )
    """)
    _map = human_z.fusi.plot.stat_map(
        bg_volume=human_mean_db,
        threshold=_threshold,
        cbar_label="Task z-score",
        bg_color="none",
        fg_color="#c9d1d9",
    )
    _fig, _ax = plt.subplots(figsize=(6, 3.6))
    _ax.set_facecolor("none")
    shade_task(_ax)
    _ax.plot(
        human_scaled.time,
        human_scaled.mean(("k", "j", "i")),
        color="#9fb7bc",
        label="Whole plane",
    )
    _ax.plot(
        human_scaled.time,
        human_scaled.where(_active).mean(("k", "j", "i")),
        color="#e94b5f",
        label="Active voxels",
    )
    _ax.set(xlabel="Time (s)", ylabel="% of rest")
    _ax.spines[["top", "right"]].set_visible(False)
    _ax.legend(frameon=False, loc="upper left")
    _fig.tight_layout()
    _size = {"max-height": "45cqh", "max-width": "100%"}
    mo.vstack(
        [
            mo.md("# Activation map"),
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            _code,
            human_top,
            mo.hstack(
                [
                    mo.image(fig_data_url(_map.figure, dpi=280), style=_size),
                    mo.image(fig_data_url(_fig, dpi=280), style=_size),
                ],
                widths=(1, 1),
                align="center",
            ),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="font-family:var(--marimo-heading-font); font-size:clamp(1.2rem, 2.5cqw, 2.2rem); font-weight:600; color:var(--primary); margin-bottom:.6rem">Hands-on</div>
      <div role="heading" aria-level="2" style="font-family:var(--marimo-heading-font); font-size:clamp(2.2rem, 6cqw, 5.5rem); font-weight:700; line-height:1.1; text-align:center">Functional connectivity</div>
    </div>
    """)


@app.cell(hide_code=True)
def _(mo, np, rest_fc):
    # Pepe, Mariani et al. (2026), preprocessed with ConfUSIus, all planes together.
    if not rest_fc.REST_FC_PATH.exists():
        raise FileNotFoundError(
            f"{rest_fc.REST_FC_PATH} is missing: run `just rest-fc` first."
        )
    _group = np.load(rest_fc.REST_FC_PATH)
    fc_matrix = rest_fc.fisher_mean(_group["matrices"])
    fc_maps = _group["maps"]
    fc_labels, fc_regions, fc_template, _brain = rest_fc.load_atlas()
    # NaN outside the brain draws as transparent rather than as the template's black.
    fc_template = fc_template.copy(
        data=np.where(_brain.values, fc_template.values, np.nan)
    )
    fc_seed_labels = rest_fc.seed_labels(fc_labels, fc_regions)
    fc_seed = mo.ui.dropdown(list(rest_fc.SEEDS), value="Thalamus", label="Seed")
    return (
        fc_labels,
        fc_maps,
        fc_matrix,
        fc_regions,
        fc_seed,
        fc_seed_labels,
        fc_template,
    )


@app.cell(hide_code=True)
def _(code_block, fc_labels, fc_template, fig_data_url, mo, plt):
    _code = code_block("""
    mice = ["cp230328a", "cp230328b", ...]  # The 42 that passed quality control.
    root = cf.datasets.fetch_pepe_mariani_2026(
        datasets=["registered", "Params"], subjects=mice
    )
    pwd = cf.load(
        root / "derivatives/registered/sub-cp230328a/.../..._chunk-{chunk}_..._pwd.nii.gz"
    )
    labels = cf.load(root / "derivatives/Params/.../..._parcellation.nii.gz")
    """)
    _fig, _axes = plt.subplots(1, 4, figsize=(12, 2.6), layout="constrained")
    _plot = fc_template.fusi.plot.volume(
        cmap="gray",
        yincrease=True,
        show_axes=False,
        show_colorbar=False,
        figure=_fig,
        axes=_axes,
        bg_color="none",
        fg_color="#c9d1d9",
    )
    _plot.add_contours(fc_labels, linewidths=0.6)
    mo.vstack(
        [
            mo.md("# Resting-state data"),
            mo.Html('<span class="acquisition-cut topic-start" hidden></span>'),
            _code,
            mo.image(fig_data_url(_fig, dpi=280), style={"height": "30cqh"}).center(),
            mo.md(
                "<span style='font-size: 0.8em'>42 sedated mice, 4 planes registered to"
                " the Allen atlas. Data: [Pepe, Mariani *et al.*, 2026]"
                "(https://doi.org/10.64898/2026.02.05.704055)</span>"
            ).center(),
        ]
    )


@app.cell(hide_code=True)
def _(code_block, mo):
    _code = code_block("""
    confounds = cf.signal.compute_compcor_confounds(
        pwd, noise_mask=white_matter_and_csf, n_components=5, detrend=True
    )
    pwd = cf.signal.clean(
        pwd, confounds=confounds, low_cutoff=0.01, high_cutoff=0.1
    )
    pwd = cf.spatial.smooth_volume(pwd, fwhm={"j": 0.3, "i": 0.3})
    pwd = cf.multipose.correct_slice_timings(pwd, method="cubic")
    pwd = pwd.isel(time=slice(125, -50))  # drop the first 5 and last 2 min
    """)
    mo.vstack(
        [
            mo.md("# Preprocessing"),
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            _code,
        ]
    )


@app.cell(hide_code=True)
def _(
    code_block,
    fc_labels,
    fc_maps,
    fc_regions,
    fc_seed,
    fc_seed_labels,
    fc_template,
    fig_data_url,
    mo,
    np,
    plt,
    rest_fc,
):
    _n = list(rest_fc.SEEDS).index(fc_seed.value) + 1
    _acronyms = rest_fc.SEEDS[fc_seed.value]
    _ids = [
        int(i)
        for i in fc_regions.index[
            fc_regions.acro.isin(_acronyms) & (fc_regions.side == "Right")
        ]
    ]
    _plane = int(np.flatnonzero((fc_seed_labels == _n).any(("j", "i")))[0])
    _code = code_block(f"""
    seed = (labels.isin({_ids}) & (labels.k == {_plane})).astype(int)  # {" + ".join(_acronyms)}
    mapper = cf.connectivity.SeedBasedMaps(seed_masks=seed)
    maps = xr.concat([mapper.fit(pwd).maps_ for pwd in mice], dim="mouse")
    group = np.tanh(np.arctanh(maps).mean("mouse"))  # through Fisher z
    group.fusi.plot.stat_map(bg_volume=template, threshold=0.1)
    """)
    _fig, _axes = plt.subplots(1, 4, figsize=(12, 2.6), layout="constrained")
    _plot = fc_labels.copy(data=fc_maps[_n - 1]).fusi.plot.stat_map(
        bg_volume=fc_template,
        threshold=0.1,
        vmax=0.4,
        yincrease=True,
        show_axes=False,
        cbar_label="Pearson r",
        figure=_fig,
        axes=_axes,
        bg_color="none",
        fg_color="#c9d1d9",
    )
    _plot.add_contours(
        (fc_seed_labels == _n).astype(int), colors="#3ad9a4", linewidths=1
    )
    mo.vstack(
        [
            mo.md("# Seed-based maps"),
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            _code,
            fc_seed,
            mo.image(fig_data_url(_fig, dpi=280), style={"height": "30cqh"}).center(),
        ]
    )


@app.cell(hide_code=True)
def _(
    Normalize,
    Patch,
    ScalarMappable,
    cf,
    code_block,
    fc_matrix,
    fc_regions,
    fig_data_url,
    mo,
    np,
    plt,
    row,
):
    _code = code_block("""
    order = regions.sort_values("Network").index
    signals = [
        pwd.vd.extract_with_labels(labels).sel(region=order)
        for pwd in mice
    ]
    fc = cf.connectivity.ConnectivityMatrix()
    matrices = fc.fit_transform(signals)
    group = np.tanh(np.arctanh(matrices).mean(axis=0))
    cf.plotting.plot_matrix(
        group, groups=regions.loc[order, "Network"]
    )
    """)
    _order = np.argsort(fc_regions["Network"].to_numpy(), kind="stable")
    _colors = {
        "BF": "#4c78a8",
        "DMNmid": "#f58518",
        "DMNpln": "#54a24b",
        "DMNth": "#e45756",
        "HC": "#b279a2",
        "LCN": "#9d755d",
    }
    _fig, _ax = plt.subplots(figsize=(7, 7), layout="constrained")
    # The small networks' names overlap on the matrix, so they go in a legend. The
    # colorbar is drawn here, inside the layout, so its labels are not cut off.
    cf.plotting.plot_matrix(
        fc_matrix[np.ix_(_order, _order)],
        groups=list(fc_regions["Network"].iloc[_order]),
        group_colors=_colors,
        show_group_labels=False,
        vmin=-0.4,
        vmax=0.4,
        auto_range=False,
        cmap="berlin",
        show_colorbar=False,
        bg_color="none",
        fg_color="#c9d1d9",
        ax=_ax,
    )
    _fig.colorbar(
        ScalarMappable(Normalize(-0.4, 0.4), "berlin"),
        ax=_ax,
        shrink=0.8,
        label="Pearson r",
    )
    _fig.legend(
        handles=[Patch(color=c, label=n) for n, c in _colors.items()],
        loc="outside lower center",
        ncol=3,
        frameon=False,
        labelcolor="#c9d1d9",
    )
    mo.vstack(
        [
            mo.md("# Correlation matrix"),
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            # row keeps the matrix at its own size: hstack would squash it to half the slide.
            row(
                [
                    _code,
                    # contain: if the row runs short of width, the matrix shrinks
                    # instead of being squeezed.
                    mo.image(
                        fig_data_url(_fig, dpi=280),
                        style={"height": "58cqh", "object-fit": "contain"},
                    ),
                ],
                gap=2,
            ),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    <div style="text-align:center; padding:clamp(2rem, 14cqh, 7rem) 1rem">
      <div style="font-family:var(--marimo-heading-font); font-size:clamp(1.2rem, 2.5cqw, 2.2rem); font-weight:600; color:var(--primary); margin-bottom:.6rem">Hands-on</div>
      <div role="heading" aria-level="2" style="font-family:var(--marimo-heading-font); font-size:clamp(2.2rem, 6cqw, 5.5rem); font-weight:700; line-height:1.1; text-align:center">PCA &amp; behavior</div>
    </div>
    """)


@app.cell(hide_code=True)
def _(mo, np):
    from puw_2026_analysis_module import freely_moving_pca

    # Cybis Pereira et al. (2026): four sessions of one rat in an open field, registered
    # then decomposed together by `just freely-moving-pca`.
    if not freely_moving_pca.PCA_PATH.exists():
        raise FileNotFoundError(
            f"{freely_moving_pca.PCA_PATH} is missing: run `just freely-moving-pca` first."
        )
    pca_maps, pca_template, pca_regions, pca_time_courses, pca_speed = (
        freely_moving_pca.load()
    )
    pca_speed_r = freely_moving_pca.speed_correlation(pca_time_courses, pca_speed)
    pca_component = mo.ui.slider(
        1, freely_moving_pca.N_COMPONENTS, value=3, show_value=True, label="Component"
    )
    # The plane is sagittal, and a little turned in the space of the atlas: the plots
    # cut the volumes along x, and leave the outside of the plane empty.
    pca_view = {
        "slice_mode": "x",
        "transpose": True,
        "show_axes": False,
        "show_colorbar": False,
        "show_titles": False,
        "resample_fill_value": np.nan,
        "bg_color": "none",
        "fg_color": "#c9d1d9",
    }

    def pca_outline(plotter):
        """Outline the regions of the atlas on a plot of the plane."""
        plotter.add_contours(
            pca_regions,
            slice_coords=[float(pca_maps.x.mean())],
            colors={
                n: color
                for n, (_, color) in enumerate(
                    freely_moving_pca.REGIONS.values(), start=1
                )
            },
            linewidths=1.6,
        )

    def pca_map(component, ax):
        """Draw the map of a component on `ax`, with the regions outlined."""
        one = pca_maps.sel(component=component)
        pca_outline(
            one.where(one != 0).fusi.plot.stat_map(
                axes=ax, cmap="berlin", vmin=-40, vmax=40, **pca_view
            )
        )
        ax.set_title(f"PC {component}")

    # The names of the regions, in the colors of their outlines.
    pca_legend = " · ".join(
        f"<span style='color: {color}'>{name}</span>"
        for name, color in freely_moving_pca.REGIONS.values()
    )
    return (
        pca_component,
        pca_legend,
        pca_map,
        pca_maps,
        pca_outline,
        pca_speed,
        pca_speed_r,
        pca_template,
        pca_view,
    )


@app.cell(hide_code=True)
def _(
    code_block,
    fig_data_url,
    mo,
    pca_legend,
    pca_outline,
    pca_speed,
    pca_template,
    pca_view,
    plt,
):
    _code = code_block("""
    root = cf.datasets.fetch_cybis_pereira_2026(subjects="rat75", acqs="slice32")
    session = root / "sub-rat75/ses-20220523"
    pwd = cf.load(session / "fusi/..._task-openfield_acq-slice32_pwd.nii.gz")
    body = pd.read_csv(session / "motion/..._acq-slice32_motion.tsv", sep="\\t")
    speed = 50 * np.hypot(body.body_x.diff(), body.body_y.diff())  # cm/s, at 50 Hz
    speed = speed.rolling(50, center=True).mean().to_xarray().interp(index=pwd.time * 50)
    """)
    _fig, (_plane, _trace) = plt.subplots(
        1, 2, figsize=(12, 3.3), width_ratios=(1, 2.2), layout="constrained"
    )
    pca_outline(
        pca_template.fusi.scale.db().fusi.plot.volume(
            axes=_plane, cmap="gray", **pca_view
        )
    )
    _trace.set_facecolor("none")
    _trace.plot(
        pca_speed.time, pca_speed.sel(session="20220523"), color="#9fb7bc", lw=1
    )
    _trace.set(xlabel="Time (s)", ylabel="Speed (cm/s)")
    _trace.spines[["top", "right"]].set_visible(False)
    mo.vstack(
        [
            mo.md("# A freely moving rat"),
            mo.Html('<span class="acquisition-cut topic-start" hidden></span>'),
            _code,
            mo.image(fig_data_url(_fig, dpi=280), style={"height": "26cqh"}).center(),
            mo.md(
                f"<span style='font-size: 0.8em'>{pca_legend}<br>1 rat in an open field, "
                "4 sessions of 12 min, one sagittal plane. Data: [Cybis Pereira *et al.*, "
                "2026](https://doi.org/10.1016/j.celrep.2025.116791)</span>"
            ).center(),
        ]
    )


@app.cell(hide_code=True)
def _(code_block, mo):
    _code = code_block("""
    pwd = cf.registration.register_volumewise(
        pwd, moving_intensity_scaling="db", learning_rate=1.0
    )
    pwd = cf.registration.resample_like(pwd, template, session_to_template)
    confounds = cf.signal.compute_compcor_confounds(
        pwd, noise_mask=white_matter_and_csf, n_components=12, detrend=True
    )
    z = cf.signal.clean(
        pwd, confounds=confounds, low_cutoff=0.01, standardize_method="zscore"
    )
    z = cf.spatial.smooth_volume(z, fwhm=0.2)
    """)
    mo.vstack(
        [
            mo.md("# Preprocessing"),
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            _code,
        ]
    )


@app.cell(hide_code=True)
def _(code_block, fig_data_url, mo, pca_legend, pca_map, pca_maps, plt):
    _code = code_block("""
    pca = cf.decomposition.PCA(n_components=6, mode="spatial", mask=brain)
    time_courses = pca.fit_transform(z)
    pca.maps_.sel(component=0).fusi.plot.stat_map(cmap="berlin")
    """)
    _fig, _axes = plt.subplots(1, 6, figsize=(16, 2.9), layout="constrained")
    for _ax, _component in zip(_axes, pca_maps.component.values):
        pca_map(int(_component), _ax)
    mo.vstack(
        [
            mo.md("# Spatial PCA"),
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            _code,
            # Six maps in one line: the width of the slide limits their size.
            mo.image(
                fig_data_url(_fig, dpi=200),
                style={"max-width": "100%", "max-height": "40cqh"},
            ).center(),
            mo.md(f"<span style='font-size: 0.8em'>{pca_legend}</span>").center(),
        ]
    )


@app.cell(hide_code=True)
def _(code_block, fig_data_url, mo, pca_component, pca_map, pca_speed_r, plt):
    _code = code_block("""
    lags = range(-40, 41)  # in volumes of 0.5 s: from -20 s to 20 s
    r = [  # in each session, then averaged
        xr.corr(time_courses.shift(time=-lag), speed, dim="time").mean("session")
        for lag in lags
    ]
    """)
    _fig, (_map, _curve) = plt.subplots(
        1, 2, figsize=(11, 3.8), width_ratios=(1, 1.5), layout="constrained"
    )
    pca_map(pca_component.value, _map)
    _curve.set_facecolor("none")
    _curve.axhline(0, color="#6e7681", lw=0.8)
    _curve.axvline(0, color="#6e7681", lw=0.8, ls=":")
    _curve.plot(
        pca_speed_r.lag,
        pca_speed_r.sel(component=pca_component.value),
        color="#e94b5f",
        lw=2.5,
    )
    _curve.set(xlabel="Lag (s)", ylabel="Pearson r", xlim=(-20, 20), ylim=(-0.3, 0.3))
    _curve.spines[["top", "right"]].set_visible(False)
    mo.vstack(
        [
            mo.md("# Components and speed"),
            mo.Html('<span class="acquisition-cut" hidden></span>'),
            _code,
            pca_component,
            mo.image(fig_data_url(_fig, dpi=280), style={"height": "42cqh"}).center(),
            mo.md(
                "<span style='font-size: 0.8em'>At a positive lag, the component follows "
                "the speed.</span>"
            ).center(),
        ]
    )


@app.cell(hide_code=True)
def _(talk_outline):
    talk_outline("Go open")


@app.cell(hide_code=True)
def _(CARD, Path, captioned, mo):
    _points = mo.md("""
    **Share datasets & methods** for reproducible analyses · **Join in:** Discord, community website, tools development
    """)
    # Open tools, by community: ours and the other fUSI tools, and the ones ours are built with.
    _groups = {
        "fUSI": [
            "EffUSIve",
            "EchoFrame",
            "fUSI-BIDS",
            "ConfUSIus",
            "OfUSA",
            "PyfUS",
            "MiniScan",
            "deConfUSIon",
        ],
        "Neuroimaging": [
            "Nilearn",
            "SimpleITK",
            "BrainGlobe",
            "BIDS & PyBIDS",
            "NiBabel",
            "napari",
            "3D Slicer & PLUS",
        ],
        "Scientific Python": [
            "NumPy",
            "SciPy",
            "xarray",
            "Dask",
            "Zarr",
            "scikit-learn",
            "Matplotlib",
            "marimo",
        ],
    }
    # A line breaks between tools only, after a dot.
    _cards = mo.Html(
        "<div style='display:flex; flex-direction:column; gap:.8rem; font-size:1.35em'>"
        + "".join(
            f"<div style='padding:.6rem 1rem; line-height:1.45; {CARD}'>"
            f"<strong style='color:var(--primary)'>{group}</strong>&emsp;"
            # Non-breaking hyphens too: scikit-learn stays whole.
            f"{'&nbsp;· '.join(tool.replace(' ', '&nbsp;').replace('-', '&#8209;') for tool in tools)}</div>"
            for group, tools in _groups.items()
        )
        + "</div>"
    )
    # Where to talk with us, the tools, these slides, and the fUSI community.
    _codes = [
        captioned(Path(f"assets/qr-{name}.png"), caption, "17cqh").text
        for name, caption in [
            ("community-discord", "Community Discord"),
            ("confusius-website", "confusius.tools"),
            ("slides", "Slides"),
            ("fusimaging", "fusimaging.org"),
        ]
    ]
    _qr = mo.Html(
        "<div style='display:grid; grid-template-columns:auto auto; gap:.8rem 2.5rem;"
        " justify-content:center; justify-items:center'>" + "".join(_codes) + "</div>"
    )
    _thanks = mo.md(
        "<p style='text-align:center; margin:0'>Thank you to all who build open tools,"
        " and to you for listening!</p>"
    )
    mo.vstack(
        [
            mo.md("# Tools, datasets & community"),
            _points,
            mo.hstack([_cards, _qr], widths=[1.3, 1], align="center", gap=2),
            _thanks,
        ],
        gap=0.8,
    )


@app.cell(hide_code=True)
def _():
    import io
    import warnings
    from pathlib import Path
    from urllib.parse import quote

    import confusius as cf
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    import xarray as xr
    from confusius.glm import FirstLevelModel
    from matplotlib.cm import ScalarMappable
    from matplotlib.colors import Normalize
    from matplotlib.patches import Patch

    from puw_2026_analysis_module import eiffel, figures, human_glm, rest_fc
    from puw_2026_analysis_module.iq_maps import IQ_MAPS_PATH
    from puw_2026_analysis_module.presentation import (
        CARD,
        FIXED,
        MOVING,
        captioned,
        code_block,
        data_url,
        fig_data_url,
        fig_png,
        file_listing,
        fragment,
        inline_svg,
        keep_napari_live,
        labelled,
        row,
        show_progress_in_marimo,
        swap_stops,
        talk_outline,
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

    # Collapse the bulky data and attribute sections of xarray reprs on slides.
    xr.set_options(display_expand_data=False, display_expand_attrs=False)

    # ConfUSIus draws its progress for a terminal or for Jupyter: send it to the cells.
    show_progress_in_marimo()
    # marimo runs no Qt event loop: let napari windows respond between the runs of the cells.
    keep_napari_live()
    return (
        CARD,
        FIXED,
        FirstLevelModel,
        IQ_MAPS_PATH,
        MOVING,
        Normalize,
        Patch,
        Path,
        ScalarMappable,
        captioned,
        cf,
        code_block,
        data_url,
        eiffel,
        fig_data_url,
        fig_png,
        figures,
        file_listing,
        fragment,
        human_glm,
        inline_svg,
        io,
        labelled,
        mo,
        np,
        plt,
        quote,
        rest_fc,
        row,
        swap_stops,
        talk_outline,
        warnings,
    )


if __name__ == "__main__":
    app.run()
