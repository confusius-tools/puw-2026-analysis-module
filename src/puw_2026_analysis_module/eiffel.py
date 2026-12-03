"""Synthetic Eiffel Tower scans, atlas, and registration figures."""

import io
from itertools import pairwise

import confusius as cf
import matplotlib.pyplot as plt
import numpy as np
import SimpleITK as sitk
import xarray as xr
from brainglobe_atlasapi.structure_class import StructuresDict
from matplotlib.patches import Rectangle
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import binary_erosion, gaussian_filter

from .presentation import ACCENT, PANEL, fig_png, loop_film

TOWER_SHAPE = (20, 80, 20)  # voxels (k, j, i)
TOWER_SPACING = (0.3, 0.15, 0.3)  # mm (z, y, x)
TOWER_GROUND = 11.0  # depth of the foot of the tower in a scan, mm
TOWER_MM_PER_M = 9.5 / 330  # the 330 m tower is 9.5 mm tall
TOWER_FLOORS = (57, 115, 276)  # heights of the three floors, m

# The template of the tower and its atlas. The template has half the voxel size of a
# scan. Its world origin is on the ground, at the outer edge of the left legs.
TEMPLATE_SHAPE = (40, 160, 40)  # voxels (k, j, i)
TEMPLATE_SPACING = (0.15, 0.075, 0.15)  # mm (z, y, x)
TEMPLATE_START = (-3.0, -10.75, -1.2)  # mm (z, y, x): where the field of view starts
# The regions of the atlas, from the ground up: (name, color).
TOWER_REGIONS = {
    1: ("Floor", "#ff9f1c"),
    2: ("Platform 1", "#ffe066"),
    3: ("Platform 2", "#9be564"),
    4: ("Top", "#c79bff"),
}

TOWER_SIDES = {1: ("W", "#ffb000"), 2: ("E", "#5aa9ff")}  # sides of the atlas


def tower_half_width(height):
    """Half the width of the tower at a height. Both are in metres."""
    return 4 + 58.5 * np.exp(-height / 81)


def tower_leg_width(height):
    """Width of one leg at a height below the second floor. Both are in metres."""
    return 25 - 10 * height / 115


def tower_arch(across):
    """Height of the arch between two legs, at a distance from the axis, in metres."""
    return 50 - 30 * (across / 36) ** 2


def tower_blood(change, amount, rng):
    """Blood in a wireframe Eiffel tower.

    `change` moves the tower: see `TOWER_CHANGES` in `slides.py`. Returns the positions
    of the blood in a scan, in mm as (z, y, x), and the amount at each position.
    """
    # (start, end, brightness) of each beam. Positions are (across, height, along)
    # in metres.
    beams = []

    def square(center, half, height):
        """Four corners of a horizontal square, in order around it."""
        return np.array(
            [
                (center[0] + a * half, height, center[1] + b * half)
                for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))
            ]
        )

    def lattice(corners_at, levels):
        """A pylon: four columns, with a ring and cross-bracing at each level."""
        for low, high in pairwise(levels):
            bottom, top = corners_at(low), corners_at(high)
            for n in range(4):
                m = (n + 1) % 4
                beams.append((bottom[n], top[n], 1.0))
                beams.append((top[n], top[m], 0.6))
                beams.append((bottom[n], top[m], 0.35))
                beams.append((bottom[m], top[n], 0.35))

    def leg(side_x, side_z):
        def corners_at(height):
            width = tower_leg_width(height)
            center = tower_half_width(height) - width / 2
            return square((side_x * center, side_z * center), width / 2, height)

        return corners_at

    # Four separate legs up to the second floor, then one pylon to the top.
    for side_x in (-1, 1):
        for side_z in (-1, 1):
            lattice(leg(side_x, side_z), [0, 14, 28, 42, 57, 72, 86, 100, 115])
    lattice(
        lambda height: square((0, 0), tower_half_width(height), height),
        np.linspace(115, 300, 15),
    )

    # The three floors: bright square decks, a little wider than the tower.
    for height in TOWER_FLOORS:
        for half in np.linspace(0.25, 1, 4) * (tower_half_width(height) + 3):
            deck = square((0, 0), half, height)
            beams.extend((deck[n], deck[(n + 1) % 4], 1.5) for n in range(4))

    # The four arches between the legs, below the first floor.
    across = np.linspace(-1, 1, 25) * 36
    rise = tower_arch(across)
    for side in (-1, 1):
        arch = np.stack([across, rise, side * tower_half_width(rise)], axis=1)
        for face in (arch, arch[:, ::-1]):
            beams.extend((face[n], face[n + 1], 0.8) for n in range(len(face) - 1))

    # The spire.
    tip = np.array((0.0, 312.0, 0.0))
    beams.extend(
        (corner, tip, 1.0) for corner in square((0, 0), tower_half_width(300), 300)
    )
    beams.append((tip, np.array((0.0, 330.0, 0.0)), 1.0))

    # Blood: random points along the beams, in mm as (z, y, x). Depth is y, so the
    # tower stands on its foot in the image.
    starts, ends, brightness = (np.array(column, float) for column in zip(*beams))
    lengths = np.linalg.norm(ends - starts, axis=1) * TOWER_MM_PER_M
    counts = np.ceil(lengths / 0.01).astype(int)
    beam = np.repeat(np.arange(len(beams)), counts)
    position = starts[beam] + rng.random((beam.size, 1)) * (ends - starts)[beam]
    across, height, along = position.T * TOWER_MM_PER_M
    points = np.stack([along, TOWER_GROUND - height, across], axis=1)
    blood = (brightness * lengths / counts)[beam]
    foot = (0, TOWER_GROUND, 0)

    def lean(degrees):
        """Lean to the right about the foot. It stays in the (y, x) plane."""
        cos, sin = np.cos(np.deg2rad(degrees)), np.sin(np.deg2rad(degrees))
        points[:] -= foot
        points[:, 1:] = points[:, 1:] @ [[cos, -sin], [sin, cos]]
        points[:] += foot

    # Move the tower.
    if change == "shift":
        points[:, 2] += amount
    elif change == "rotation":
        lean(amount)
    elif change == "shear":
        points[:, 2] += amount * (TOWER_GROUND - points[:, 1])
    elif change == "bend":
        # A smooth bump with a radius of about 1.5 mm.
        distance = np.linalg.norm(points - (0, 5.5, 0), axis=1)
        points[:, 2] += amount * np.exp(-(distance**2) / (2 * 1.5**2))
    elif change == "other":
        size, degrees = amount
        points[:] = foot + size * (points - foot)
        lean(degrees)
    return points, blood


def simulate_tower(change, amount, seed):
    """Simulate a power Doppler volume of a wireframe Eiffel tower.

    `change` moves the tower before the scan: see `TOWER_CHANGES` in `slides.py`.
    Returns the power as a (k, j, i) array.
    """
    rng = np.random.default_rng(seed)
    points, blood = tower_blood(change, amount, rng)

    # The scan. In each frame, the probe sees random blood scatterers through its
    # point spread function. Power Doppler is the mean power of the frames.
    edges = [
        (np.arange(size + 1) - size / 2) * step
        for size, step in zip(TOWER_SHAPE, TOWER_SPACING)
    ]
    edges[1] -= edges[1][0]  # depth starts at the probe
    amplitude = np.sqrt(np.histogramdd(points, bins=edges, weights=blood)[0])
    psf = np.divide((0.15, 0.045, 0.06), TOWER_SPACING)  # standard deviation, voxels
    n_frames = 16
    signal = np.zeros(TOWER_SHAPE)
    for _ in range(n_frames):
        scatterers = rng.normal(size=TOWER_SHAPE) + 1j * rng.normal(size=TOWER_SHAPE)
        signal += np.abs(gaussian_filter(amplitude * scatterers, psf)) ** 2
    # The noise grows with depth, like the gain: 0.6 dB per mm. The brightest blood
    # is 30 dB above the noise at the probe.
    depth = edges[1][:-1, None]
    noise = 10 ** (0.06 * depth) * rng.gamma(n_frames, 1 / n_frames, TOWER_SHAPE)
    return (1000 * signal / signal.max() + noise).astype(np.float32)


def project_tower(volume):
    """The maximum intensity projection along z, in the place of the middle slice."""
    middle = volume.isel(k=[volume.sizes["k"] // 2])
    return middle.copy(data=volume.max("k").values[None])


def build_tower_atlas():
    """Build the template of the tower and its regions, as a ConfUSIus atlas."""
    foot = tower_half_width(0) * TOWER_MM_PER_M
    edges = [
        first + np.arange(size + 1) * step
        for first, size, step in zip(TEMPLATE_START, TEMPLATE_SHAPE, TEMPLATE_SPACING)
    ]

    # The template: what the mean of many scans gives. It has no speckle and no noise,
    # and it is a little smoother than one scan, because towers never align exactly.
    points, blood = tower_blood("none", 0, np.random.default_rng(100))
    points += (0, -TOWER_GROUND, foot)
    power = np.histogramdd(points, bins=edges, weights=blood)[0]
    power = gaussian_filter(power, np.divide((0.15, 0.045, 0.06), TEMPLATE_SPACING))
    template = (1000 * power / power.max() + 1).astype(np.float32)

    # The regions: the solid envelope of the tower, cut at the three floors. Positions
    # are (across, height, along) in metres, as in `tower_blood`.
    z, y, x = np.meshgrid(*[(e[:-1] + e[1:]) / 2 for e in edges], indexing="ij")
    across, height, along = np.array([x - foot, -y, z]) / TOWER_MM_PER_M
    margin = 4  # the envelope is a little wider than the beams
    half_width = tower_half_width(np.clip(height, 0, None))
    inside = (
        (height >= 0)
        & (height <= 330 + margin)
        & (abs(across) <= half_width + margin)
        & (abs(along) <= half_width + margin)
    )
    for distance in (across, along):
        # The opening between two legs, under an arch.
        between_legs = abs(distance) < half_width - tower_leg_width(height) - margin
        inside &= ~(between_legs & (height < tower_arch(distance) - margin))
    regions = (inside * (np.digitize(height, TOWER_FLOORS) + 1)).astype(np.int32)
    sides = np.where(across < 0, 1, 2).astype(np.int8)

    def volume(data, **attrs):
        return cf.create_voxeldata(
            data,
            dims=("k", "j", "i"),
            spacing=TEMPLATE_SPACING,
            origin=[e[0] + step / 2 for e, step in zip(edges, TEMPLATE_SPACING)],
            attrs=attrs,
        )

    # ConfUSIus reads the names and the colors of the regions from a BrainGlobe
    # structure tree. Its root is the whole tower.
    def structure(n, name, color, path):
        return {
            "id": n,
            "name": name,
            "acronym": name.lower(),
            "rgb_triplet": [int(color[c : c + 2], 16) for c in (1, 3, 5)],
            "structure_id_path": path,
            "mesh_filename": None,
        }

    structures = StructuresDict(
        [
            structure(5, "Tower", "#ffffff", [5]),
            *(structure(n, *region, [5, n]) for n, region in TOWER_REGIONS.items()),
        ]
    )
    return xr.Dataset(
        {
            "template": volume(template, cmap="gray"),
            "annotation": volume(
                regions,
                rgb_lookup={n: info["rgb_triplet"] for n, info in structures.items()},
                roi_labels={n: info["name"] for n, info in structures.items()},
            ),
            "hemispheres": volume(sides, left=1, right=2),
        },
        attrs={
            "name": "eiffel_tower",
            "structures": structures,
            "world_to_base": np.eye(4),
        },
    )


def render_tower_spaces(scan):
    """Draw the projection of the tower in voxel space, then in world space.

    Returns one PNG per space.
    """
    power_db = 10 * np.log10(scan.values[0] / scan.values.max())
    # Voxel space has no size in mm: draw every voxel as a square of the smallest
    # spacing, so the two spaces fit in one frame.
    unit = min(scan.fusi.spacing[dim] for dim in "ji")
    voxel_dim = {"x": "i", "y": "j"}
    voxel_box = {dim: (0, scan.sizes[voxel_dim[dim]] * unit) for dim in "xy"}
    world_box = scan.fusi.affine.bounding_box
    limits = {
        dim: (min(world_box[dim][0], 0) - 0.4, world_box[dim][1] + 0.4) for dim in "xy"
    }

    def render(box, world):
        fig, ax = plt.subplots(figsize=(4.4, 7.6), layout="constrained")
        ax.imshow(
            power_db,
            cmap="gray",
            vmin=-27,
            vmax=0,
            extent=(*box["x"], *box["y"][::-1]),
            interpolation="bicubic",
        )
        ax.set_facecolor(PANEL)
        ax.set_xlim(*limits["x"])
        ax.set_ylim(*limits["y"][::-1])
        for axis, dim in ((ax.xaxis, "x"), (ax.yaxis, "y")):
            if world:
                axis.set_major_locator(plt.MultipleLocator(2))
                axis.set_label_text(f"{dim} (mm)")
            else:
                indices = np.arange(0, scan.sizes[voxel_dim[dim]] + 1, 10)
                axis.set_ticks(indices * unit, indices)
                axis.set_label_text(f"{voxel_dim[dim]} (voxels)")
        ax.grid(True, color="white", alpha=0.13, lw=0.7)
        ax.plot(0, 0, "+", color=ACCENT, ms=20, mew=3, zorder=5, label="origin")
        fig.legend(loc="outside lower center", frameon=False)
        return fig_png(fig)

    return render(voxel_box, world=False), render(world_box, world=True)


def film_tower_registration(fixed, moving, **settings):
    """Register the projection of a moving tower to the reference, and film it.

    Returns the picture before registration (PNG), the film (a looping animated
    WebP), and the transform that ConfUSIus found.
    """
    peak = float(fixed.max())
    # 40 pixels for each mm, as (width, height).
    size = [round(40 * fixed.sizes[dim] * fixed.fusi.spacing[dim]) for dim in "ij"]

    def shade(scan):
        """Shades from 0 to 1, over the top 22 dB of the reference."""
        return np.clip(1 + 10 * np.log10(scan[0] / peak) / 22, 0, 1)

    reference = shade(fixed.values)

    def picture(scan):
        """The reference in red and the moving scan in cyan: they add to white."""
        moved = shade(scan)
        colors = np.uint8(255 * np.dstack([reference, moved, moved]))
        return Image.fromarray(colors).resize(size, Image.Resampling.BICUBIC)

    # The state before registration, then one more at each iteration.
    pictures = [picture(moving.values)]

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

        def update(self):
            # `.T` gives back the (k, j, i) order.
            pictures.append(picture(sitk.GetArrayFromImage(self.resample()).T))

        def close(self):
            pass

    _, transform, _ = cf.registration.register_volume(
        moving,
        fixed,
        fixed_intensity_scaling="sqrt",
        moving_intensity_scaling="sqrt",
        show_progress=True,
        progress_plotter=Recorder,
        **settings,
    )

    before = io.BytesIO()
    pictures[0].save(before, format="PNG")
    return before.getvalue(), loop_film(pictures), transform


def render_tower_warp(moving, bspline):
    """Draw the warp of a B-spline registration, as arrows on the moving tower (PNG).

    Each arrow shows the motion of one position of the moving tower, at its true
    length. The color of an arrow is its length.
    """
    # ConfUSIus samples the B-spline on the grid of the tower. This field goes from the
    # reference to the moving tower: its inverse is the motion of the moving tower.
    field = cf.registration.sample_displacement_field_like(bspline, moving)
    field = cf.registration.invert_displacement_field(field)
    # One arrow each 0.9 mm along x and each 0.6 mm along y: longer than any arrow.
    arrows = field.isel(k=0, j=slice(2, None, 4), i=slice(1, None, 3))
    u, v = arrows.sel(component="i").values, arrows.sel(component="j").values

    box = moving.fusi.affine.bounding_box
    # 40 pixels for each mm, like the films.
    fig = plt.figure(figsize=[0.4 * (box[dim][1] - box[dim][0]) for dim in "xy"])
    ax = fig.add_axes((0, 0, 1, 1))
    # Shades from 0 to 1, over the top 22 dB of the tower.
    power = moving.values[0] / moving.values.max()
    ax.imshow(
        np.clip(1 + 10 * np.log10(power) / 22, 0, 1),
        cmap="gray",
        vmin=0,
        vmax=1,
        extent=(*box["x"], *box["y"][::-1]),
        interpolation="bicubic",
    )
    ax.quiver(
        arrows["x"].values,
        arrows["y"].values,
        u,
        v,
        np.hypot(u, v),
        cmap="autumn",
        angles="xy",
        scale_units="xy",
        scale=1,
        width=0.012,
    )
    ax.axis("off")
    return fig_png(fig, dpi=100)


def render_tower_atlas(template, regions):
    """Draw the template in its world space, under the regions of the atlas (PNG)."""
    box = template.fusi.affine.bounding_box
    fig, ax = plt.subplots(figsize=(4.4, 7.6), layout="constrained")
    ax.imshow(
        10 * np.log10(template.values[0] / template.values.max()),
        cmap="gray",
        vmin=-27,
        vmax=0,
        extent=(*box["x"], *box["y"][::-1]),
        interpolation="bicubic",
    )
    ax.set_facecolor(PANEL)
    ax.set_xlim(box["x"][0] - 0.4, box["x"][1] + 0.4)
    ax.set_ylim(box["y"][1] + 0.4, box["y"][0] - 0.4)
    for axis, dim in ((ax.xaxis, "x"), (ax.yaxis, "y")):
        axis.set_major_locator(plt.MultipleLocator(2))
        axis.set_label_text(f"{dim} (mm)")
    ax.grid(True, color="white", alpha=0.13, lw=0.7)
    ax.plot(0, 0, "+", color=ACCENT, ms=20, mew=3, zorder=5, label="origin")
    # World positions of the voxel centers, along each axis of the picture.
    x, y = regions["x"].isel(k=0, j=0), regions["y"].isel(k=0, i=0)
    for label, (_, color) in TOWER_REGIONS.items():
        # A little blur takes the voxel steps out of the outline.
        smooth = gaussian_filter(np.float32(regions.values[0] == label), 0.8)
        ax.contour(x, y, smooth, levels=[0.5], colors=color, linewidths=2)
    fig.legend(loc="outside lower center", frameon=False)
    return fig_png(fig)


def film_template_registration(template, regions, volume, **settings):
    """Register a volume to a template, and film it under the regions of the atlas.

    The film shows the template in red and the volume in cyan, in the space of the
    template. Returns the film (a looping animated WebP), and two pictures (PNG) of the
    registered volume in grey under the regions: in the space of the template, and in
    its own space. Also returns the affine from the template to the volume.
    """

    def shade(values, peak):
        """Shades from 0 to 1 for a (k, j, i) array, over the top 22 dB under a peak."""
        power = np.maximum(values[0], 1e-9) / float(peak)
        return np.clip(1 + 10 * np.log10(power) / 22, 0, 1)

    red, grey = (
        shade(template.values, template.max()),
        shade(volume.values, volume.max()),
    )

    def picture(red, cyan, grid, labels):
        """Shades in red and in cyan, under the outlines of the regions.

        The same shades in red and in cyan give a grey picture.
        """
        # 40 pixels for each mm, as (width, height).
        size = [round(40 * grid.sizes[dim] * grid.fusi.spacing[dim]) for dim in "ij"]
        image = Image.fromarray(np.uint8(255 * np.dstack([red, cyan, cyan])))
        image = np.array(image.resize(size, Image.Resampling.BICUBIC))
        for label, (_, color) in TOWER_REGIONS.items():
            # A little blur takes the voxel steps out of the edge of the region. Then
            # keep a line 2 pixels wide inside it.
            region = gaussian_filter(np.float32(labels[0] == label), 0.8)
            region = Image.fromarray(np.uint8(255 * region))
            region = np.array(region.resize(size, Image.Resampling.BICUBIC)) > 127
            image[region & ~binary_erosion(region, iterations=2)] = [
                int(color[c : c + 2], 16) for c in (1, 3, 5)
            ]
        return Image.fromarray(image)

    def png(image):
        buffer = io.BytesIO()
        image.save(buffer, format="PNG")
        return buffer.getvalue()

    # The pictures of the film, then the last state of the volume and of the regions.
    frames, moved, pulled = [], [], []

    class Recorder:
        """ConfUSIus calls `update` at each iteration of the optimizer."""

        def __init__(self, method, fixed_image, moving_image, *, resample_kwargs, **_):
            # The regions, as an image on the grid of the template. `.T` goes between
            # the (k, j, i) order and the order of SimpleITK.
            labels = np.broadcast_to(regions.values, fixed_image.GetSize()).T
            labels = sitk.GetImageFromArray(np.ascontiguousarray(labels, np.uint8))
            labels.CopyInformation(fixed_image)
            # The grid of the volume with 2 samples for each voxel of the picture: the
            # regions keep a fine outline in the space of the volume.
            fine = sitk.Expand(moving_image, [1, 2, 2])

            def resample():
                # The transform goes from the template to the volume. It pulls the
                # volume onto the template. Its inverse pulls the regions onto the
                # volume.
                transform = method.GetInitialTransform()
                moved = sitk.Resample(
                    moving_image,
                    fixed_image,
                    transform,
                    sitk.sitkLinear,
                    resample_kwargs["fill_value"],
                )
                pulled[:] = [
                    sitk.Resample(
                        labels, fine, transform.GetInverse(), sitk.sitkNearestNeighbor
                    )
                ]
                return sitk.GetArrayFromImage(moved).T

            self.resample = resample
            # The state before the first iteration.
            self.update()

        def update(self):
            moved[:] = [shade(self.resample(), volume.max())]
            frames.append(picture(red, moved[0], template, regions.values))

        def close(self):
            pass

    _, affine, _ = cf.registration.register_volume(
        volume,
        template,
        fixed_intensity_scaling="sqrt",
        moving_intensity_scaling="sqrt",
        show_progress=True,
        progress_plotter=Recorder,
        **settings,
    )
    # The two results show the volume alone, in grey, under the regions.
    in_template = picture(moved[0], moved[0], template, regions.values)
    in_world = picture(grey, grey, volume, sitk.GetArrayFromImage(pulled[0]).T)
    return loop_film(frames), png(in_template), png(in_world), affine


def picture_tower_sides(volume, sides, names):
    """Draw a volume with its two sides in two colors (PNG).

    `sides` is 1 or 2 on a grid over the field of view of the volume, and 0 outside
    the tower. `names` gives the letter and the color of each side: the letter goes
    beside the foot of its side.
    """
    # 40 pixels for each mm, as (width, height).
    size = [round(40 * volume.sizes[dim] * volume.fusi.spacing[dim]) for dim in "ij"]

    def enlarge(values):
        """Values from 0 to 1 on a grid, at the size of the picture."""
        image = Image.fromarray(np.uint8(255 * values))
        return np.array(image.resize(size, Image.Resampling.BICUBIC)) / 255

    # Shades from 0 to 1, over the top 22 dB of the volume.
    power = volume.values[0] / volume.values.max()
    shade = enlarge(np.clip(1 + 10 * np.log10(power) / 22, 0, 1))
    colors = np.ones((*shade.shape, 3))
    letters = []
    for side, (letter, color) in names.items():
        # A little blur takes the voxel steps out of the edge of the side.
        mask = enlarge(gaussian_filter(np.float32(sides == side), 0.8))
        rgb = np.array([int(color[c : c + 2], 16) for c in (1, 3, 5)]) / 255
        colors += mask[..., None] * (rgb - 1)
        # The first side is on the left of the picture.
        rows, columns = np.nonzero(mask > 0.5)
        foot = columns[rows > rows.max() - 40]
        beside = foot.min() - 26 if side == 1 else foot.max() + 26
        letters.append(((beside, rows.max() - 14), letter, color))
    picture = Image.fromarray(np.uint8(255 * shade[..., None] * colors))
    draw = ImageDraw.Draw(picture)
    for position, letter, color in letters:
        draw.text(
            position, letter, fill=color, anchor="mm", font=ImageFont.load_default(40)
        )
    png = io.BytesIO()
    picture.save(png, format="PNG")
    return png.getvalue()


def draw_tower_views():
    """Draw the tower from above, with the two views of it (PNG).

    The template shows the south face of the tower. Our volume shows its north face.
    """
    fig, ax = plt.subplots(figsize=(4, 6), layout="constrained")
    for side, (letter, color) in TOWER_SIDES.items():
        sign = (-1, 1)[side - 1]
        ax.fill_between([0, sign], -1, 1, color=color, alpha=0.85, lw=0)
        ax.text(1.55 * sign, 0, letter, color=color, ha="center", va="center", size=34)
    # The four legs go to the top of the tower.
    for corner in (-1, 1):
        ax.plot([-1, 1], [-corner, corner], color=PANEL, lw=2)
    ax.add_patch(Rectangle((-0.3, -0.3), 0.6, 0.6, color=PANEL))
    for sign, name in ((-1, "Template"), (1, "Our volume")):
        ax.annotate(
            "",
            xy=(0, 1.25 * sign),
            xytext=(0, 2.35 * sign),
            arrowprops={"arrowstyle": "-|>", "color": "white", "lw": 2.5},
        )
        ax.text(0, 2.8 * sign, name, ha="center", va="center", size=24)
    ax.set(xlim=(-2.1, 2.1), ylim=(-3.15, 3.15), aspect="equal")
    ax.axis("off")
    return fig_png(fig)
