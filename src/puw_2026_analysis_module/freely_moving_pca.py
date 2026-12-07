"""The PCA of a freely moving rat of the hands-on slides: Cybis Pereira et al. (2026).

Simplified from figure 2 of the ConfUSIus paper (`08_plot_pca.py`). A rat explores an
open field in four sessions of 12 min. One sagittal plane is imaged every 0.5 s, and
DeepLabCut tracks the body of the rat. The sessions are registered to one template and
cleaned, then a spatial PCA decomposes them together. The slides compare the time
course of each component with the speed of the rat.

The paper also keeps only the voxels of a brain mask drawn by hand. Here, the brain is
the brain of the atlas, in the field of view that the four sessions share.

The registration takes about 8 min: too slow to run in the deck. Run
`just freely-moving-pca` from the repository root; the slides load `PCA_PATH`.
"""

import json
from pathlib import Path

import confusius as cf
import numpy as np
import pandas as pd
import xarray as xr

SUBJECT = "rat75"
ACQUISITION = "slice32"
# The probe was reversed in this session: it is flipped laterally. The other sessions
# take its times.
REFERENCE_SESSION = "20220527"
PCA_PATH = Path("data/freely_moving_pca")

# From the template of the sessions to the Waxholm atlas of the rat (z, y, x in mm): a
# sagittal plane, 3.8 mm from the midline. Fitted by hand in napari for the paper.
TEMPLATE_TO_ATLAS = np.array(
    [
        [0.0, 0.05652695, -0.923748, 18.36755704],
        [0.0, 0.9212827, 0.05637609, -1.01059912],
        [1.0, 0.0, 0.0, 14.213],
        [0.0, 0.0, 0.0, 1.0],
    ]
)
# The regions outlined on the maps: their name, and the color of the same region in
# the Allen atlas of the mouse.
REGIONS = {
    "SS": ("Somatosensory cortex", "#188064"),
    "Vis": ("Visual cortex", "#08858c"),
    "Str": ("Striatum", "#98d6f9"),
    "HF": ("Hippocampal formation", "#7ed04b"),
}
N_COMPONENTS = 6


def _root():
    return cf.datasets.fetch_cybis_pereira_2026(
        datasets="rawdata",
        subjects=SUBJECT,
        acqs=ACQUISITION,
        datatypes=["fusi", "motion"],
        print_citation=False,
    )


def load_sessions():
    """Download the recordings if needed, and load them on the times of the reference.

    Returns
    -------
    dict[str, (time, k, j, i) xarray.DataArray]
        Power Doppler of each session, the reference session first.
    """
    paths = sorted(
        _root().glob(
            f"sub-{SUBJECT}/ses-*/fusi/*_task-openfield_acq-{ACQUISITION}_pwd.nii.gz"
        ),
        key=lambda path: (f"ses-{REFERENCE_SESSION}" not in path.name, path.name),
    )
    reference, *others = [cf.load(path).compute() for path in paths]
    recordings = [reference.copy(data=reference.values[..., ::-1])] + [
        cf.timing.resample_time(recording, reference.time) for recording in others
    ]
    sessions = [path.parent.parent.name.removeprefix("ses-") for path in paths]
    assert sessions[0] == REFERENCE_SESSION, sessions
    return dict(zip(sessions, recordings))


def _median(volumes):
    return xr.concat(volumes, dim="volume", join="override").median("volume")


def align(recordings):
    """Correct the motion of each session, then register the sessions to one template.

    The template starts as the median of one volume of each session: its quietest
    volume, the one with the least power Doppler. Three affine passes and one B-spline
    pass follow. Each pass registers every session to the template of the pass before,
    from its last transform, then makes a new template.

    Parameters
    ----------
    recordings : dict[str, xarray.DataArray]
        From `load_sessions`.

    Returns
    -------
    aligned : list[(time, k, j, i) xarray.DataArray]
        Each session, on the grid of the template.
    template : (k, j, i) xarray.DataArray
        Median of the quietest volumes of the registered sessions.
    in_view : (k, j, i) xarray.DataArray
        True where every session has data.
    """
    quiet = [int(r.sum(("k", "j", "i")).argmin("time")) for r in recordings.values()]
    frames = [r.isel(time=time) for r, time in zip(recordings.values(), quiet)]
    corrected = [
        cf.registration.register_volumewise(
            recording,
            reference_time=time,
            moving_intensity_scaling="db",
            learning_rate=1.0,
        )
        for recording, time in zip(recordings.values(), quiet)
    ]

    decibels = {
        "fixed_intensity_scaling": "db",
        "moving_intensity_scaling": "db",
        "learning_rate": 1.0,
    }
    template, transforms = _median(frames), [None] * len(frames)
    for kind in ["affine", "affine", "affine", "bspline"]:
        mesh = {"mesh_size": (4, 4, 4)} if kind == "bspline" else {}
        registered, transforms, _ = zip(
            *(
                cf.registration.register_volume(
                    frame,
                    template,
                    transform_type=kind,
                    initialization=start,
                    **mesh,
                    **decibels,
                )
                for frame, start in zip(frames, transforms)
            )
        )
        template = _median(registered)

    aligned = [
        cf.registration.resample_like(recording, template, transform)
        for recording, transform in zip(corrected, transforms)
    ]
    in_view = [
        cf.registration.resample_like(
            xr.ones_like(frame),
            template,
            transform,
            interpolation="nearest",
            fill_value=0,
        )
        > 0.5
        for frame, transform in zip(frames, transforms)
    ]
    return (
        aligned,
        template,
        xr.concat(in_view, "session", join="override").all("session"),
    )


def atlas_masks(template):
    """Sample the Waxholm atlas of the rat on a template that is in its space.

    Parameters
    ----------
    template : (k, j, i) xarray.DataArray
        In the space of the atlas: after `TEMPLATE_TO_ATLAS`.

    Returns
    -------
    brain, noise : (k, j, i) xarray.DataArray
        True in the brain, and in its white matter and ventricles.
    regions : (k, j, i) xarray.DataArray
        Region `n` of `REGIONS` (from 1) is labelled `n`, the rest 0. It keeps the
        39 um of the atlas, finer than the template: the outlines are smooth.
    """
    atlas = cf.datasets.fetch_brainglobe_atlas("whs_sd_rat_39um")
    on_template = atlas.atlas.resample_like(template, np.eye(4))
    masks = on_template.atlas.get_masks(["Brain", "wmt", "V"]) > 0

    native = atlas.annotation.vd.spacing
    fine = atlas.atlas.resample(
        np.eye(4),
        output_sizes={
            dim: round(template.sizes[dim] * template.vd.spacing[dim] / native[dim])
            for dim in native
        },
        output_spacing=native,
        output_origin=template.vd.origin,
        output_direction=template.vd.direction,
        interpolation="nearest",
    )
    outlined = fine.atlas.get_masks(list(REGIONS)) > 0
    regions = sum(
        n * outlined.sel(mask=name, drop=True)
        for n, name in enumerate(REGIONS, start=1)
    ).astype("uint8")
    brain = masks.sel(mask="Brain", drop=True)
    return brain, masks.sel(mask=["wmt", "V"]).any("mask"), regions


def body_speed(session, time):
    """Speed of the body of the rat in a session, at the times of the volumes.

    Parameters
    ----------
    session : str
        One key of `load_sessions`.
    time : (time,) array_like
        Times of the volumes, in seconds.

    Returns
    -------
    (time,) numpy.ndarray
        Speed in cm/s, smoothed over 1 s. NaN after the end of the tracking.
    """
    stem = f"sub-{SUBJECT}_ses-{session}_task-openfield_tracksys-DLC_acq-{ACQUISITION}"
    path = _root() / f"sub-{SUBJECT}/ses-{session}/motion/{stem}_motion.tsv"
    rate = json.loads(path.with_suffix(".json").read_text())["SamplingFrequency"]
    body = pd.read_csv(path, sep="\t")
    speed = rate * np.hypot(body.body_x.diff(), body.body_y.diff())
    speed = speed.rolling(round(rate), min_periods=1, center=True).mean()
    return np.interp(
        time, np.arange(len(speed)) / rate, speed, left=np.nan, right=np.nan
    )


def clean(recording, noise):
    """Clean a session, then scale each voxel to a z-score.

    High-pass at 0.01 Hz, aCompCor (12 components of the white matter and the
    ventricles), then spatial smoothing (FWHM 0.2 mm).
    """
    confounds = cf.signal.compute_compcor_confounds(
        recording, noise_mask=noise, n_components=12, detrend=True
    )
    cleaned = cf.signal.clean(
        recording, low_cutoff=0.01, confounds=confounds, standardize_method="zscore"
    )
    return cf.spatial.smooth_volume(cleaned, fwhm=0.2)


def compute():
    """Run the whole analysis, from the dataset to the components.

    Returns
    -------
    maps : (component, k, j, i) xarray.DataArray
        Spatial map of each component, 0 outside the brain.
    template : (k, j, i) xarray.DataArray
        Template of the sessions, in the space of the atlas.
    regions : (k, j, i) xarray.DataArray
        Labels of `REGIONS`, from `atlas_masks`.
    time_courses : (session, time, component) xarray.DataArray
        Time course of each component in each session.
    speed : (session, time) xarray.DataArray
        Speed of the rat in cm/s, from `body_speed`.
    """
    recordings = load_sessions()
    aligned, template, in_view = align(recordings)
    template = template.vd.apply(TEMPLATE_TO_ATLAS)
    brain, noise, regions = atlas_masks(template)
    in_view = in_view.vd.apply(TEMPLATE_TO_ATLAS)

    cleaned = [
        clean(session.vd.apply(TEMPLATE_TO_ATLAS), noise & in_view)
        for session in aligned
    ]
    time = cleaned[0].time
    duration = float(time[-1])
    # One long recording: each session starts when the session before ends.
    together = xr.concat(
        [
            session.assign_coords(time=("time", time.values + n * duration, time.attrs))
            for n, session in enumerate(cleaned)
        ],
        dim="time",
        coords="different",
        compat="equals",
    )
    # Outside the field of view, a voxel is constant: its z-score is NaN.
    pca = cf.decomposition.PCA(
        n_components=N_COMPONENTS, mode="spatial", random_state=42, mask=brain & in_view
    )
    time_courses = pca.fit_transform(together.fillna(0)).transpose("time", "component")

    sessions = {"session": list(recordings), "time": time}
    components = range(1, N_COMPONENTS + 1)
    time_courses = xr.DataArray(
        time_courses.values.reshape(len(recordings), time.size, N_COMPONENTS),
        dims=("session", "time", "component"),
        coords={**sessions, "component": components},
    )
    speed = xr.DataArray(
        [body_speed(session, time.values) for session in recordings],
        dims=("session", "time"),
        coords=sessions,
    )
    maps = pca.maps_.assign_coords(component=components)
    return maps, template, regions, time_courses, speed


def load():
    """Load what `just freely-moving-pca` saved: the values that `compute` returns."""
    maps, template, regions = (
        cf.load(PCA_PATH / f"{name}.zarr").compute()
        for name in ["maps", "template", "regions"]
    )
    signals = xr.open_zarr(PCA_PATH / "signals.zarr").load()
    # As floats: a plot fills the outside of the turned plane with NaN.
    regions = regions.astype("float32")
    return maps, template, regions, signals.time_courses, signals.speed


def speed_correlation(time_courses, speed, max_lag=20.0):
    """Correlate the time course of each component with the speed, at each lag.

    The correlation is computed in each session, then averaged over the sessions.

    Parameters
    ----------
    time_courses, speed : xarray.DataArray
        From `compute` or `load`.
    max_lag : float, default: 20.0
        Largest lag, in seconds.

    Returns
    -------
    (lag, component) xarray.DataArray
        Pearson r. At a positive `lag` (in seconds), the component follows the speed.
    """
    step = float(time_courses.time[1] - time_courses.time[0])
    lags = np.arange(-round(max_lag / step), round(max_lag / step) + 1)
    correlations = [
        xr.corr(time_courses.shift(time=-lag), speed, dim="time").mean("session")
        for lag in lags
    ]
    return xr.concat(correlations, dim=pd.Index(lags * step, name="lag"))


if __name__ == "__main__":
    maps, template, regions, time_courses, speed = compute()
    PCA_PATH.mkdir(parents=True, exist_ok=True)
    for name, volume in {
        "maps": maps,
        "template": template,
        "regions": regions,
    }.items():
        cf.save(volume, PCA_PATH / f"{name}.zarr", mode="w")
    xr.Dataset({"time_courses": time_courses, "speed": speed}).to_zarr(
        PCA_PATH / "signals.zarr", mode="w"
    )
    print(f"Saved {PCA_PATH}")
