"""Figures for the coordinate-space and real fUSI worked examples."""

import tempfile
from pathlib import Path

import confusius as cf
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

from .presentation import ACCENT, OUTLINE, PANEL, fig_png


def render_navigation_slices(path):
    """Save three coronal Doppler slices above their filled Allen CCF labels."""
    template = cf.datasets.fetch_template_brunner_grillet_2021(print_citation=False)
    atlas = cf.datasets.fetch_brainglobe_atlas("allen_mouse_10um")
    annotation = atlas.annotation
    scale = np.diag([5, 5, 5, 1])
    # The published template is already in CCF; sample the 10 µm labels on its 50 µm grid.
    np.testing.assert_allclose(
        annotation.fusi.affine.voxel_to_world @ scale,
        template.fusi.affine.voxel_to_world,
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
    zoomed = scan.fusi.translate([-scan.fusi.origin[dim] for dim in "zyx"])
    spacing = np.array([scan.fusi.spacing[dim] for dim in "kji"])
    # Voxel space has no physical size: draw every voxel as a cube of the smallest
    # spacing, so the scan keeps a comparable size on screen.
    unit = spacing.min()
    voxels = zoomed.fusi.zoom(unit / spacing, center=(0, 0, 0))
    rotated = zoomed.fusi.rotate(rotation_deg, "z", center=(0, 0, 0))
    translated = rotated.fusi.translate(shift_mm)
    stops = [voxels, zoomed, rotated, translated]
    affines = [np.eye(4)] + [stop.fusi.affine.voxel_to_world for stop in stops[1:]]

    # One fixed frame for all stops, so the scan visibly moves inside it.
    boxes = [stop.fusi.affine.bounding_box for stop in stops]
    limits = {
        dim: (
            min(box[dim][0] for box in boxes) - 0.6,
            max(box[dim][1] for box in boxes) + 0.6,
        )
        for dim in "zyx"
    }
    box_before = zoomed.fusi.affine.bounding_box
    # (slice normal, horizontal axis, vertical axis, name)
    views = [
        ("z", "x", "y", "coronal"),
        ("x", "z", "y", "sagittal"),
        ("y", "x", "z", "horizontal"),
    ]
    voxel_dim = dict(zip("zyx", "kji"))

    def render(step):
        data = stops[step]
        center = data.fusi.affine.geometry_center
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
        return angio.fusi.affine.apply(angio.affines["world_to_qform"])

    fixed, moving = load_angio(sessions[0]), load_angio(sessions[1])
    # register_volume returns the transform from fixed world to moving world.
    registered, fixed_to_moving, _ = cf.registration.register_volume(
        moving=moving, fixed=fixed, transform_type="rigid"
    )
    affines = {
        "fixed": fixed.fusi.affine.voxel_to_world,
        "moving": moving.fusi.affine.voxel_to_world,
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
    spacing = recording.fusi.spacing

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


def render_atlas_overlay():
    """Register one mouse slice to a fUSI template and draw the Allen atlas on it."""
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
    slice_z = placement[0, 3] + recording.fusi.origin["z"]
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
    recording_to_atlas = template.attrs["affines"]["world_to_sform"] @ np.linalg.inv(
        affine
    )
    atlas = cf.datasets.fetch_brainglobe_atlas("allen_mouse_100um", check_latest=False)
    labels = atlas.atlas.resample_like(recording, recording_to_atlas).annotation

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
