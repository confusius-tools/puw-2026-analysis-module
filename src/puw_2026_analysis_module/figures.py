"""Figures for the standardization, coordinate-space and real fUSI worked examples."""

import io
import tempfile
from pathlib import Path

import confusius as cf
import matplotlib.pyplot as plt
import numpy as np
import SimpleITK as sitk
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from PIL import Image, ImageDraw

from .presentation import ACCENT, OUTLINE, PANEL, fig_png, loop_film

# The PubMed query that counts the papers on fUSI of the brain. `[tiab]` is a search in
# the title and the abstract.
FUSI_PAPERS_QUERY = (
    '("functional ultrasound"[tiab] OR "fUS imaging"[tiab] OR "fUSI"[tiab] '
    'OR "functional ultrafast ultrasound"[tiab]) '
    'AND (brain[tiab] OR cerebral[tiab] OR neuro*[tiab] OR "spinal cord"[tiab])'
)


REST_TRACE_COLORS = ("#68bded", "#75efbd", "#f7b76c")
TASK_RESPONSE_COLOR = "#ce9af5"


def render_task_rest_traces():
    """Draw task events and illustrative measured CBV and resting traces."""
    dt = 0.1
    time = np.arange(0, 40 + dt, dt)
    onsets = np.array([3, 8, 24])
    events = np.zeros_like(time)
    events[np.rint(onsets / dt).astype(int)] = 1

    def gamma_shape(shape):
        curve = time ** (shape - 1) * np.exp(-time)
        return curve / curve.max()

    hrf = gamma_shape(6) - 0.15 * gamma_shape(16)
    cbv = np.convolve(events, hrf)[: time.size]
    cbv += 0.035 * np.sin(2.5 * time) + 0.023 * np.sin(4.1 * time)

    rng = np.random.default_rng(42)
    lag = np.arange(-30, 31) * dt
    smoothing = np.exp(-0.5 * (lag / 0.65) ** 2)

    def fluctuations():
        noise = rng.normal(size=time.size + smoothing.size - 1)
        trace = np.convolve(noise, smoothing, mode="valid")
        return (trace - trace.mean()) / trace.std()

    shared = fluctuations()
    region_a = 0.8 * shared + 0.6 * fluctuations()
    region_b = 0.8 * shared + 0.6 * fluctuations()
    region_c = 0.15 * shared + np.sqrt(1 - 0.15**2) * fluctuations()
    rest_traces = (region_a, region_b, region_c)
    rest_limit = 1.15 * np.abs(rest_traces).max()
    axis_color = "#9fb7bc"
    pictures = []
    for trace, color, limits in (
        (None, "#e94b5f", (-0.04, 1.12)),
        (cbv, TASK_RESPONSE_COLOR, (-0.25, 1.15 * cbv.max())),
        *(
            (trace, color, (-rest_limit, rest_limit))
            for trace, color in zip(rest_traces, REST_TRACE_COLORS, strict=True)
        ),
    ):
        fig, ax = plt.subplots(figsize=(5.4, 1.18), facecolor="#111720")
        fig.subplots_adjust(left=0.035, right=0.965, bottom=0.29, top=0.92)
        ax.set_facecolor("#111720")
        ax.axhline(0, color="#364257", linewidth=0.8)
        if trace is None:
            ax.vlines(onsets, 0, 0.91, color=color, linewidth=1.8)
            ax.plot(
                onsets,
                np.full_like(onsets, 0.91, dtype=float),
                "^",
                color=color,
                markersize=4,
            )
        else:
            ax.plot(time, trace, color=color, linewidth=1.8)
        ax.set(xlim=(0, 40), ylim=limits, yticks=[], xticks=np.arange(0, 41, 10))
        ax.set_xticklabels(["0", "10", "20", "30", "40 s"])
        ax.tick_params(axis="x", colors=axis_color, labelsize=10, length=3, pad=2)
        for side in ("left", "top", "right"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(axis_color)
        pictures.append(fig_png(fig, 170))
    return tuple(pictures)


def render_navigation_slices(path):
    """Save three coronal Doppler slices above their filled Allen CCF labels."""
    template = cf.datasets.fetch_template_brunner_grillet_2021(print_citation=False)
    atlas = cf.datasets.fetch_brainglobe_atlas("allen_mouse_10um")
    annotation = atlas.annotation
    scale = np.diag([5, 5, 5, 1])
    # The published template is already in CCF; sample the 10 µm labels on its 50 µm grid.
    np.testing.assert_allclose(
        annotation.vd.voxel_to_world @ scale,
        template.vd.voxel_to_world,
    )
    k = np.array([96, 140, 184])
    doppler = template.isel(k=k).to_numpy()
    labels = annotation.isel(
        k=5 * k, j=slice(None, None, 5), i=slice(None, None, 5)
    ).to_numpy()
    assert labels.shape == doppler.shape and np.all((labels != 0).any(axis=(1, 2)))

    ap_mm = k * 0.05
    volume = cf.create_voxeldata(
        doppler,
        dims=("k", "j", "i"),
        spacing=(ap_mm[1] - ap_mm[0], 0.05, 0.05),
        origin=(ap_mm[0], 0, 0),
    )
    mask = volume.copy(data=labels).assign_attrs(annotation.attrs)
    vmax = np.nanpercentile(doppler[doppler > 0], 99.5)
    background = "#090c10"
    cmap = plt.get_cmap("inferno").with_extremes(under=background, bad=background)
    fig, axes = plt.subplots(2, 3, figsize=(10.8, 5.3), facecolor=background)
    options = {
        "slice_mode": "z",
        "slice_coords": ap_mm.tolist(),
        "bg_color": background,
        "show_axes": False,
        "show_titles": False,
        "show_colorbar": False,
        "figure": fig,
    }
    cf.plotting.plot_volume(
        volume, cmap=cmap, vmin=0.015 * vmax, vmax=vmax, axes=axes[0], **options
    )
    cf.plotting.plot_volume(
        mask,
        cmap=mask.attrs["cmap"].with_extremes(bad=background),
        threshold=0.5,
        resample_interpolation="nearest",
        axes=axes[1],
        **options,
    )
    for ax, ap in zip(axes[0], ap_mm, strict=True):
        ax.set_title(f"CCF AP {ap:.1f} mm", color="#f8f9fb", fontsize=17)
    for y, label in ((0.70, "fUSI"), (0.25, "Allen CCF")):
        fig.text(
            0.018,
            y,
            label,
            color="#f8f9fb",
            fontsize=15,
            rotation=90,
            ha="center",
            va="center",
        )
    fig.subplots_adjust(
        left=0.04, right=1, bottom=0, top=0.92, wspace=0.04, hspace=0.06
    )
    fig.savefig(path, dpi=150, facecolor=fig.get_facecolor())
    plt.close(fig)


def render_space_stops(rotation_deg, shift_mm):
    """Draw one 3D scan at each stop from voxel space to physical space.

    Returns one PNG and one voxel-to-world affine per stop.
    """
    root = Path(
        cf.datasets.fetch_nunez_elizalde_2022(
            subjects="CR022",
            sessions="20201007",
            datatypes="susi",
            print_citation=False,
        )
    )
    scan = (
        cf.load(root / "sub-CR022/ses-20201007/susi/sub-CR022_ses-20201007_pwd.nii.gz")
        .fusi.scale.db()
        .compute()
    )

    # Put the first voxel at the world origin, so the affine starts as a pure zoom.
    zoomed = scan.vd.translate([-scan.vd.origin[dim] for dim in "zyx"])
    spacing = np.array([scan.vd.spacing[dim] for dim in "kji"])
    # Voxel space has no physical size: draw every voxel as a cube of the smallest
    # spacing, so the scan keeps a comparable size on screen.
    unit = spacing.min()
    voxels = zoomed.vd.zoom(unit / spacing, center=(0, 0, 0))
    rotated = zoomed.vd.rotate(rotation_deg, "z", center=(0, 0, 0))
    translated = rotated.vd.translate(shift_mm)
    stops = [voxels, zoomed, rotated, translated]
    affines = [np.eye(4)] + [stop.vd.voxel_to_world for stop in stops[1:]]

    # One fixed frame for all stops, so the scan visibly moves inside it.
    boxes = [stop.vd.bounding_box for stop in stops]
    limits = {
        dim: (
            min(box[dim][0] for box in boxes) - 0.6,
            max(box[dim][1] for box in boxes) + 0.6,
        )
        for dim in "zyx"
    }
    box_before = zoomed.vd.bounding_box
    # (slice normal, horizontal axis, vertical axis, name)
    views = [
        ("z", "x", "y", "coronal"),
        ("x", "z", "y", "sagittal"),
        ("y", "x", "z", "horizontal"),
    ]
    voxel_dim = dict(zip("zyx", "kji"))

    def render(step):
        data = stops[step]
        center = data.vd.geometry_center
        width_x, height_y, width_z = (np.ptp(limits[dim]) for dim in "xyz")
        fig = plt.figure(figsize=(11, 11 * (height_y + width_z) / (width_x + width_z)))
        grid = fig.add_gridspec(
            2,
            2,
            width_ratios=[width_x, width_z],
            height_ratios=[height_y, width_z],
            wspace=0.03,
            hspace=0.03,
            left=0.075,
            right=0.995,
            top=0.995,
            bottom=0.075,
        )
        axes = {
            "coronal": fig.add_subplot(grid[0, 0]),
            "sagittal": fig.add_subplot(grid[0, 1]),
            "horizontal": fig.add_subplot(grid[1, 0]),
        }
        for normal, horizontal, vertical, name in views:
            ax = axes[name]
            # plot_volume resamples the scan onto the screen grid through its affine.
            cf.plotting.plot_volume(
                data,
                slice_mode=normal,
                slice_coords=[center[normal]],
                axes=ax,
                transpose=name == "sagittal",
                cmap="gray",
                vmin=-16,
                vmax=-6,
                show_colorbar=False,
                show_titles=False,
                bg_color=PANEL,
                resample_fill_value=np.nan,
            )
            ax.set_xlim(*limits[horizontal])
            ax.set_ylim(*limits[vertical][::-1])
            ax.set_aspect("equal")
            for axis, dim in ((ax.xaxis, horizontal), (ax.yaxis, vertical)):
                if step == 0:
                    indices = np.arange(0, limits[dim][1] / unit, 40)
                    axis.set_ticks(indices * unit, [f"{index:g}" for index in indices])
                    axis.set_label_text(f"{voxel_dim[dim]} (voxels)")
                else:
                    axis.set_ticks(np.arange(0, limits[dim][1], 2))
                    axis.set_label_text(f"{dim} (mm)")
            ax.grid(True, color="white", alpha=0.13, lw=0.7)
            ax.plot(0, 0, "+", color=ACCENT, ms=20, mew=3, zorder=5)
            if step >= 2:
                (h0, h1), (v0, v1) = box_before[horizontal], box_before[vertical]
                ax.add_patch(
                    Rectangle(
                        (h0, v0),
                        h1 - h0,
                        v1 - v0,
                        fill=False,
                        edgecolor=OUTLINE,
                        linestyle="--",
                        linewidth=1.8,
                        zorder=4,
                    )
                )
            ax.text(
                0.985,
                0.975,
                name,
                transform=ax.transAxes,
                ha="right",
                va="top",
                alpha=0.75,
            )
        # The coronal view shares x with the view below it and y with the one beside it.
        axes["coronal"].tick_params(labelbottom=False)
        axes["coronal"].set_xlabel("")
        axes["sagittal"].tick_params(labelleft=False)
        axes["sagittal"].set_ylabel("")

        handles = [
            Line2D(
                [],
                [],
                marker="+",
                ls="",
                color=ACCENT,
                ms=16,
                mew=3,
                label="origin (0, 0, 0)",
            )
        ]
        if step >= 2:
            handles.append(
                Line2D([], [], ls="--", color=OUTLINE, lw=1.8, label="before rotation")
            )
        fig.legend(
            handles=handles,
            loc="center",
            bbox_to_anchor=grid[1, 1].get_position(fig),
            frameon=False,
        )
        return fig_png(fig)

    return [render(step) for step in range(len(stops))], affines


def film_session_registration():
    """Register one rat slice from two consecutive days, and film it.

    The film shows the first day in red and the second day in cyan: they add to white.
    Returns a looping animated WebP.
    """
    sessions = ["20220523", "20220524"]
    root = Path(
        cf.datasets.fetch_cybis_pereira_2026(
            datasets="rawdata",
            subjects="rat75",
            sessions=sessions,
            acqs="slice32",
            datatypes="susi",
            print_citation=False,
        )
    )

    def load_angio(session):
        angio = (
            cf.load(
                root
                / f"sub-rat75/ses-{session}/susi"
                / f"sub-rat75_ses-{session}_acq-slice32_rec-minframe2d_pwd.nii.gz"
            )
            .fusi.scale.db()
            .compute()
        )
        # This dataset's sform space is not metric: work in its qform space.
        return angio.vd.apply(angio.vd.affines["world_to_qform"])

    fixed, moving = load_angio(sessions[0]), load_angio(sessions[1])
    # 40 pixels for each mm, as (width, height).
    size = [round(40 * fixed.sizes[dim] * fixed.vd.spacing[dim]) for dim in "ij"]

    def shade(values, limits):
        """Shades from 0 to 1 for a (k, j, i) array in dB, between two limits."""
        low, high = limits
        return np.clip((values[0] - low) / (high - low), 0, 1)

    # Each day has its own limits: its 2nd and 98th percentiles.
    red = shade(fixed.values, np.nanpercentile(fixed.values, [2, 98]))
    limits = np.nanpercentile(moving.values, [2, 98])
    pictures = []

    class Recorder:
        """ConfUSIus calls `update` at each iteration of the optimizer."""

        def __init__(self, method, fixed_image, moving_image, *, resample_kwargs, **_):
            self.resample = lambda: sitk.Resample(
                moving_image,
                fixed_image,
                method.GetInitialTransform(),
                sitk.sitkLinear,
                resample_kwargs["fill_value"],
            )
            # The state before the first iteration.
            self.update()

        def update(self):
            # `.T` gives back the (k, j, i) order.
            cyan = shade(sitk.GetArrayFromImage(self.resample()).T, limits)
            colors = np.uint8(255 * np.dstack([red, cyan, cyan]))
            pictures.append(
                Image.fromarray(colors).resize(size, Image.Resampling.BICUBIC)
            )

        def close(self):
            pass

    cf.registration.register_volume(
        moving=moving,
        fixed=fixed,
        transform_type="rigid",
        show_progress=True,
        progress_plotter=Recorder,
    )
    return loop_film(pictures)


def render_motion_correction():
    """Animate a freely-moving recording, before and after motion correction.

    Returns a looping animated WebP.
    """
    root = Path(
        cf.datasets.fetch_cybis_pereira_2026(
            datasets="rawdata",
            subjects="rat75",
            sessions="20220523",
            acqs="slice32",
            datatypes="fusi",
            print_citation=False,
        )
    )
    # A short window with visible motion.
    recording = (
        cf.load(
            root
            / "sub-rat75/ses-20220523/fusi"
            / "sub-rat75_ses-20220523_task-openfield_acq-slice32_pwd.nii.gz"
        )
        .isel(time=slice(220, 340))
        .compute()
    )
    corrected = cf.registration.register_volumewise(
        recording,
        transform="rigid",
        moving_intensity_scaling="db",
        metric="correlation",
        learning_rate=1.0,
        show_progress=False,
    )

    # The motion is smaller than one voxel, so the full view hides it: zoom on a
    # column of cortex with its penetrating vessels.
    zoom = {"k": 0, "j": slice(4, 84), "i": slice(52, 98)}
    before = recording.fusi.scale.db().isel(zoom).values
    after = corrected.fusi.scale.db().isel(zoom).values
    vmin, vmax = np.nanpercentile(before, [2, 99.8])
    spacing = recording.vd.spacing

    fig, axes = plt.subplots(1, 2, figsize=(8, 6.2), layout="constrained")
    images = []
    for ax, title, frames in zip(axes, ("Before", "After"), (before, after)):
        images.append(
            ax.imshow(
                frames[0],
                cmap="gray",
                vmin=vmin,
                vmax=vmax,
                aspect=spacing["j"] / spacing["i"],
                interpolation="bicubic",
            )
        )
        ax.set_title(title)
        ax.set_axis_off()

    def show_frame(index):
        images[0].set_data(before[index])
        images[1].set_data(after[index])

    # The recording runs at 2.5 frames per second: play it about 5 times faster.
    animation = FuncAnimation(fig, show_frame, frames=before.shape[0])
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "motion.webp"
        animation.save(path, writer=PillowWriter(fps=12))
        data = path.read_bytes()
    plt.close(fig)
    return data


def register_to_allen():
    """Register one mouse slice to a fUSI template and put the Allen atlas on it.

    Returns
    -------
    recording : (k, j, i) xarray.DataArray
        Mean power Doppler of the slice, in dB.
    labels : (k, j, i) xarray.DataArray
        Allen annotation labels on the voxels of the slice.
    """
    template = cf.datasets.fetch_template_pepe_mariani_2026(
        print_citation=False
    ).compute()
    root = Path(
        cf.datasets.fetch_nunez_elizalde_2022(
            subjects="CR022",
            sessions="20201007",
            tasks="spontaneous",
            acqs="slice02",
            datatypes="fusi",
            print_citation=False,
        )
    )
    recording = (
        cf.load(
            root
            / "sub-CR022/ses-20201007/fusi"
            / "sub-CR022_ses-20201007_task-spontaneous_acq-slice02_pwd.nii.gz"
        )
        .mean(dim="time")
        .fusi.scale.db()
        .compute()
    )

    # Rough manual placement of the slice in the template (done once in napari). The
    # registration needs it as a starting point and then refines it.
    placement = np.eye(4)
    placement[:3, 3] = (5.594638656430411, -2.50293925701927, 5.6650243788545875)
    slice_z = placement[0, 3] + recording.vd.origin["z"]
    fixed = template.sel(z=slice(slice_z - 1.0, slice_z + 1.0)).fusi.scale.db()
    _, affine, _ = cf.registration.register_volume(
        moving=recording,
        fixed=fixed,
        transform_type="affine",
        metric="correlation",
        convergence_window_size=50,
        number_of_iterations=500,
        learning_rate=1.0,
        initialization=np.linalg.inv(placement),
    )

    # The template carries its own transform to Allen space: chain the two.
    recording_to_atlas = template.vd.affines["world_to_sform"] @ np.linalg.inv(affine)
    atlas = cf.datasets.fetch_brainglobe_atlas("allen_mouse_100um", check_latest=False)
    labels = atlas.atlas.resample_like(recording, recording_to_atlas).annotation
    return recording, labels


# Allen regions for a readable outline: cortical areas are the children of the
# isocortex (315); the others are whole structures. See
# https://atlas.brain-map.org for the hierarchy.
ISOCORTEX = 315
COARSE_REGIONS = {
    1089: "Hippocampal formation",
    549: "Thalamus",
    1097: "Hypothalamus",
    477: "Striatum",
    803: "Pallidum",
    313: "Midbrain",
    698: "Olfactory areas",
    703: "Cortical subplate",
    1009: "Fiber tracts",
    73: "Ventricles",
}


def coarse_allen_labels(labels):
    """Merge Allen labels into cortical areas and large structures.

    Parameters
    ----------
    labels : xarray.DataArray
        Allen annotation labels, as from `register_to_allen`.

    Returns
    -------
    xarray.DataArray
        The same voxels, labelled with a cortical area (such as VIS) or one of
        `COARSE_REGIONS`. Other labels, outside the brain included, are kept.
    """
    structures = cf.datasets.fetch_brainglobe_atlas(
        "allen_mouse_100um", check_latest=False
    ).atlas.structures

    def coarse(label):
        if label not in structures:
            return label
        path = structures[label]["structure_id_path"]
        if ISOCORTEX in path[:-1]:
            return path[path.index(ISOCORTEX) + 1]
        return next((region for region in path if region in COARSE_REGIONS), label)

    mapping = {label: coarse(label) for label in np.unique(labels.values).tolist()}
    return labels.copy(data=np.vectorize(mapping.get)(labels.values))


def render_atlas_overlay():
    """Register one mouse slice to a fUSI template and draw the Allen atlas on it."""
    recording, labels = register_to_allen()
    fig, ax = plt.subplots(figsize=(6.4, 4.8), layout="constrained")
    plotter = cf.plotting.plot_volume(
        recording,
        axes=ax,
        slice_mode="z",
        cmap="gray",
        show_colorbar=False,
        show_titles=False,
        show_axes=False,
        bg_color=PANEL,
    )
    plotter.add_contours(labels)
    return fig_png(fig)


def render_space_definitions():
    """Draw three by three voxels in three kinds of space (one PNG for each space).

    Each picture writes, in each voxel, its position in one space. One voxel is red:
    its position changes from one space to the next.
    """
    step = 0.2  # size of a voxel, mm
    # Off the middle: with origins at opposite corners, the middle voxel would have the
    # same position in both metric spaces.
    highlight = (2, 0)

    def render(position, origin=None):
        # All the pictures have one size and one scale, 1 inch for each voxel.
        fig, ax = plt.subplots(figsize=(3.8, 3.8))
        fig.subplots_adjust(0, 0, 1, 1)
        for i, j in np.ndindex(3, 3):
            red = (i, j) == highlight
            ax.add_patch(
                Rectangle(
                    (i - 0.44, j - 0.44),
                    0.88,
                    0.88,
                    fc="#d32f2f" if red else PANEL,
                    ec="w",
                )
            )
            numbers = ", ".join(position(i, j)).replace("-", "\N{MINUS SIGN}")
            weight = "bold" if red else "normal"
            ax.text(i, j, numbers, ha="center", va="center", size=12, weight=weight)
        if origin:
            # The origin, at a corner of the grid, with its two axes along the edges.
            # The axes are drawn just outside the grid, the origin where they meet.
            x, y, to_right, to_bottom = origin
            x, y = x - 0.15 * to_right, y - 0.15 * to_bottom
            ax.plot(x, y, "+", color=ACCENT, ms=20, mew=3)
            for along_x, along_y in [(to_right, 0), (0, to_bottom)]:
                ax.annotate(
                    "",
                    xy=(x + 0.9 * along_x, y + 0.9 * along_y),
                    xytext=(x + 0.25 * along_x, y + 0.25 * along_y),
                    arrowprops={"arrowstyle": "-|>", "color": ACCENT, "lw": 2},
                )
        ax.set(xlim=(-0.9, 2.9), ylim=(2.9, -0.9), aspect="equal")
        ax.axis("off")
        return fig_png(fig)

    def millimetres(x, y, to_right, to_bottom):
        """The position of the center of each voxel, from an origin along two axes."""
        # `+ 0.0` turns a negative zero into zero.
        return lambda i, j: (
            f"{to_right * (i - x) * step + 0.0:.1f}",
            f"{to_bottom * (j - y) * step + 0.0:.1f}",
        )

    # The world origin is the top left corner of the grid.
    world = (-0.5, -0.5, 1, 1)
    # A reference space has its own origin, here the bottom right corner, and its axes
    # can point the other way.
    reference = (2.5, 2.5, -1, -1)
    return {
        "Voxel space": render(lambda i, j: (str(i), str(j))),
        "World space": render(millimetres(*world), origin=world),
        "Reference space": render(millimetres(*reference), origin=reference),
    }


# Margins of the filter film, in rows of the recording, so a plot beside the film
# can line its axes up with the panels.
FILM_HEADER = 4
FILM_FOOTER = 30


def film_height(raw):
    """Height in pixels of the filter film of `raw`, margins included."""
    return FILM_HEADER + raw.sizes["j"] + FILM_FOOTER


def _framed(picture):
    """Put a picture between the film margins and double each column.

    Voxels are about twice as wide as they are tall: doubling the columns makes
    them about square.
    """
    canvas = np.full(
        (FILM_HEADER + picture.shape[0] + FILM_FOOTER, picture.shape[1], 3),
        (9, 12, 16),
        dtype=np.uint8,
    )
    canvas[FILM_HEADER : FILM_HEADER + picture.shape[0]] = picture
    return Image.fromarray(np.repeat(canvas, 2, axis=1))


def render_filter_anatomy(raw, labels):
    """Draw the mean power Doppler with the Allen regions outlined, as a PNG.

    The outlines are in the regions' atlas colors, so the audience can tell where
    the activity of the filter film is. The picture matches the film's voxels and
    margins: show it at the same height, with `image-rendering: pixelated`.

    Parameters
    ----------
    raw : (time, k, j, i) xarray.DataArray
        Power Doppler, with one slice (`k` of size 1).
    labels : (k, j, i) xarray.DataArray
        Allen annotation labels on the voxels of `raw`, from `register_to_allen`.

    Returns
    -------
    bytes
        A PNG.
    """
    mean = raw.mean("time").isel(k=0).values
    decibels = 10 * np.log10(mean / mean.max())
    low, high = np.percentile(decibels, [1, 99])
    gray = np.clip((decibels - low) / (high - low), 0, 1)
    anatomy = np.repeat((gray * 255).astype(np.uint8)[..., None], 3, axis=2)

    regions = labels.isel(k=0).values
    structures = cf.datasets.fetch_brainglobe_atlas(
        "allen_mouse_100um", check_latest=False
    ).atlas.structures
    # Outside the brain (label 0) has no Allen color.
    inside = np.isin(regions, list(structures.keys()))
    edges = np.zeros(regions.shape, dtype=bool)
    edges[1:] |= regions[1:] != regions[:-1]
    edges[:, 1:] |= regions[:, 1:] != regions[:, :-1]
    # Draw the brain's lower and right borders on the brain side too.
    edges[:-1] |= inside[:-1] & ~inside[1:]
    edges[:, :-1] |= inside[:, :-1] & ~inside[:, 1:]
    for j, i in zip(*np.nonzero(edges & inside)):
        anatomy[j, i] = structures[regions[j, i]]["rgb_triplet"]

    picture = io.BytesIO()
    _framed(anatomy).save(picture, format="PNG")
    return picture.getvalue()


def render_filter_film(raw, filtered, frames=slice(200, 500, 2), fps=15):
    """Animate filtered power Doppler, as an animated WebP.

    Each frame is the filtered signal in % change from the mean of `raw`, on a
    symmetric color scale (the 99th percentile of the frames shown). The film keeps
    the recording's resolution, with each column doubled to about square voxels,
    between `FILM_HEADER` and `FILM_FOOTER` rows of margin: show it with
    `image-rendering: pixelated`.

    Parameters
    ----------
    raw, filtered : (time, k, j, i) xarray.DataArray
        Power Doppler before and after filtering, with one slice (`k` of size 1).
    frames : slice, default: slice(200, 500, 2)
        Frames to show. The default skips the start, where filters ring, and shows
        90 s of a 0.3 s recording at every other frame.
    fps : int, default: 15
        Frames per second of the film.

    Returns
    -------
    bytes
        A looping animated WebP.
    """
    mean = raw.mean("time")
    change = ((filtered - filtered.mean("time")) / mean * 100).isel(time=frames, k=0)
    change = change.values
    # Cyclic: zero change is the dark middle, rises go red and falls go blue.
    colormap = plt.get_cmap("twilight")
    limit = np.percentile(np.abs(change), 99)
    colors = colormap(np.clip(change / limit / 2 + 0.5, 0, 1))[..., :3]
    pictures = [_framed((frame * 255).astype(np.uint8)) for frame in colors]

    film = io.BytesIO()
    pictures[0].save(
        film,
        format="WEBP",
        save_all=True,
        append_images=pictures[1:],
        duration=round(1000 / fps),
        loop=0,
        # Noisy frames compress poorly: a marimo output must stay under 10 MB.
        quality=60,
    )
    return film.getvalue()


def render_foot_table():
    """Cut the top of a table of the feet of Europe (1848), with boxes on the lengths.

    The last column is a length in metres. Red boxes: a foot, different in each place.
    Green boxes: a metre, the same everywhere. Returns a PNG.
    """
    page = Image.open(Path("assets/foot-table-1848.jpg")).convert("RGB")
    draw = ImageDraw.Draw(page)
    first, pitch = 279.5, 26.55  # center of the first row and distance between rows, px
    # Rows of the table, from 0 (Baden) to 12 (Lemberg), by the unit that they give.
    boxes = {"#d81e3c": (0, 1, 3, 4, 5, 7, 9, 10, 12), "#1a9850": (2, 6)}
    for color, rows in boxes.items():
        for row in rows:
            y = first + row * pitch
            draw.rectangle((545, y - 12, 616, y + 12), outline=color, width=3)
    buffer = io.BytesIO()
    page.crop((40, 88, 632, 614)).save(buffer, "PNG")
    return buffer.getvalue()


def render_reproducibility_survey():
    """Draw the answers to "Is there a reproducibility crisis?" as a ring (PNG).

    The numbers are from the survey of 1,576 researchers in Baker (2016), Nature 533,
    452-454 (https://doi.org/10.1038/533452a). The drawing is ours.
    """
    # Answer: share (%), color, then the side of the label that points to the ring and
    # its distance from the center (the two labels at the top go above the ring).
    answers = {
        "Yes, a significant\ncrisis": (52, "#e94b5f", "right", 1.1),
        "Yes, a slight\ncrisis": (38, "#f29aa6", "left", 1.1),
        "No, there is\nno crisis": (3, "#5aa9ff", "left", 1.38),
        "Don't know": (7, "#8a96a8", "right", 1.38),
    }
    fig, ax = plt.subplots(figsize=(9.4, 6.1))
    fig.subplots_adjust(0, 0, 1, 1)
    shares, colors, _, _ = zip(*answers.values())
    wedges, _ = ax.pie(shares, colors=colors, startangle=90, wedgeprops={"width": 0.3})
    for wedge, (answer, (share, color, side, radius)) in zip(wedges, answers.items()):
        angle = np.deg2rad((wedge.theta1 + wedge.theta2) / 2)
        x, y = radius * np.cos(angle), radius * np.sin(angle)
        ax.text(
            x, y, f"{share}%", color=color, size=28, weight="bold", ha=side, va="bottom"
        )
        ax.text(x, y - 0.03, answer, color=color, size=17, ha=side, va="top")
    question = "Is there a\nreproducibility\ncrisis?"
    ax.text(0, 0, question, size=23, weight="bold", ha="center", va="center")
    ax.set(xlim=(-2.5, 2.2), ylim=(-1.3, 1.75), aspect="equal")
    return fig_png(fig)


def render_fusi_publications():
    """Draw the number of PubMed records on fUSI of the brain, for each year (PNG).

    Counted on 2026-11-30 with `FUSI_PAPERS_QUERY`, one search for each year of
    publication (E-utilities `esearch`, `datetype=pdat`). The first fUSI paper is from
    2011. 2026 is not complete.
    ponytail: the counts are typed here, the slide needs no network. Count again to
    add a year.
    """
    counts = (3, 1, 1, 5, 5, 3, 7, 9, 9, 19, 24, 24, 32, 36, 59)
    years = range(2011, 2011 + len(counts))
    fig, ax = plt.subplots(figsize=(7.6, 5), layout="constrained")
    ax.bar(years, counts, color="#e94b5f", width=0.75)
    ax.set(xticks=years[::2], ylabel="Papers each year", facecolor="none")
    ax.spines[["top", "right"]].set_visible(False)
    return fig_png(fig)
