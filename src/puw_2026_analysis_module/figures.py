"""Figures for the coordinate-space and real fUSI worked examples."""

import io
import tempfile
from pathlib import Path

import confusius as cf
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from PIL import Image

from .presentation import ACCENT, OUTLINE, PANEL, fig_png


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


def render_session_registration():
    """Register one rat slice from two consecutive days.

    Returns the overlays as PNGs (before, after, and the pair), and the affines of
    the registration.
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
    # register_volume returns the transform from fixed world to moving world.
    registered, fixed_to_moving, _ = cf.registration.register_volume(
        moving=moving, fixed=fixed, transform_type="rigid"
    )
    affines = {
        "fixed": fixed.vd.voxel_to_world,
        "moving": moving.vd.voxel_to_world,
        "moving_to_fixed": np.linalg.inv(fixed_to_moving),
    }

    def overlay(panels):
        fig, axes = plt.subplots(
            1,
            len(panels),
            figsize=(6.5 * len(panels), 5.2),
            layout="constrained",
            squeeze=False,
        )
        for ax, (title, image) in zip(axes[0], panels):
            cf.plotting.plot_composite(
                fixed,
                image,
                axes=ax,
                show_titles=False,
                show_axes=False,
                bg_color=PANEL,
            )
            ax.set_title(title)
        return fig_png(fig)

    before = ("Before", moving)
    after = ("After rigid registration", registered)
    pngs = {
        "before": overlay([before]),
        "after": overlay([after]),
        "pair": overlay([before, after]),
    }
    return pngs, affines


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
    recording_to_atlas = template.vd.affines["world_to_sform"] @ np.linalg.inv(
        affine
    )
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
    """Draw a line of ten voxels in three kinds of space (one PNG for each space).

    Each picture writes, in each voxel, its position in one space.
    """
    first = 2.0  # center of the first voxel, in voxel widths from the left
    step = 0.2  # size of a voxel, mm

    def render(numbers, origin=None):
        fig, ax = plt.subplots(figsize=(10.36, 1.75))
        fig.subplots_adjust(0, 0, 1, 1)
        for voxel, number in enumerate(numbers):
            left = first + voxel - 0.5
            ax.add_patch(Rectangle((left + 0.06, 0.06), 0.88, 0.88, fc=PANEL, ec="w"))
            ax.text(first + voxel, 0.5, number, ha="center", va="center", size=17)
        if origin:
            # The origin of the space, with the direction of its axis.
            x, y, direction = origin
            ax.plot(x, y, "+", color=ACCENT, ms=20, mew=3)
            ax.annotate(
                "",
                xy=(x + 0.75 * direction, y),
                xytext=(x + 0.25 * direction, y),
                arrowprops={"arrowstyle": "-|>", "color": ACCENT, "lw": 2},
            )
            ax.text(13.6, 0.5, "mm", ha="left", va="center", size=19)
        # The same room above and below the voxels: an origin can go under them.
        ax.set(xlim=(0, 14.8), ylim=(-0.75, 1.75), aspect="equal")
        ax.axis("off")
        return fig_png(fig)

    def millimetres(origin, direction):
        """The position of the center of each voxel, from an origin along an axis."""
        return [
            f"{direction * (first + voxel - origin) * step:.1f}" for voxel in range(10)
        ]

    middle = first + 4.5
    return {
        "Voxel space": render([str(voxel) for voxel in range(10)]),
        # The origin of the world is beside the first voxel.
        "World space": render(millimetres(0.5, 1), origin=(0.5, 0.5, 1)),
        # A reference space has its own origin, here in the middle of the voxels, and
        # its axis can point the other way.
        "Reference space": render(millimetres(middle, -1), origin=(middle, -0.4, -1)),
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
