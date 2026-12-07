"""The human task GLM of the hands-on slides: Rabut et al. (2024), Fig. 4D.

Adapted from the ConfUSIus example "Create a VoxelData array from a MAT file"
(docs/examples/01_io/02_create_voxeldata_from_mat.py). The recording is a power
Doppler plane of a human subject performing a task, imaged through an acoustically
transparent cranial window (https://doi.org/10.1126/scitranslmed.adj3143).
"""

from functools import partial
from pathlib import Path

import confusius as cf
import h5py
import numpy as np
import pandas as pd
import pooch
import xarray as xr
from confusius.glm import gamma_hrf
from remotezip import RemoteZip

RECORD_URL = "https://data.caltech.edu/api/records/f3y3k-em558/files/data.zip/content"
MEMBER = "data/human/S2R1.mat"

# The single-gamma human fUSI HRF of the paper: tau = 0.7, delta = 3 s, n = 3.
HUMAN_FUSI_HRF = partial(
    gamma_hrf, time_length=16.0, peak_delay=2 * 0.7, dispersion=0.7, onset=3.0
)


def load_recording():
    """Download the recording if needed, and load it as VoxelData.

    Only the recording's MAT file (63 MB) is extracted from the dataset's archive.

    Returns
    -------
    power_doppler : (time, k, j, i) xarray.DataArray
        Power Doppler, cropped to 10-30 mm deep, on a uniform time grid.
    task : (time,) xarray.DataArray
        1 during task blocks, 0 at rest, on the same time grid.
    """
    cache_dir = Path(pooch.os_cache("confusius")) / "rabut_2024_human_glm"
    cache_dir.mkdir(parents=True, exist_ok=True)
    mat_path = cache_dir / Path(MEMBER).name
    if not mat_path.exists():
        with (
            RemoteZip(RECORD_URL) as archive,
            archive.open(MEMBER) as source,
            mat_path.open("wb") as target,
        ):
            target.write(source.read())

    with h5py.File(mat_path, "r") as mat:
        # Flipped laterally, to match the orientation of the paper's figures.
        doppler = np.flip(mat["dop"][()].astype("float32"), axis=1)
        task = mat["task"][:, 0].astype("float32")
        timestamps = mat["timestamps"][0]
        wavelength = float(mat["UF/Lambda"][0, 0])

    power_doppler = cf.create_voxeldata(
        doppler,
        dims=("time", "i", "j"),
        time=timestamps,
        spacing=(1.0, wavelength, 0.3),
        name="power_doppler",
    ).sel(y=slice(10.0, 30.0))
    # The timestamps jitter a little: put both on a uniform grid.
    step = float(np.median(np.diff(timestamps)))
    power_doppler = cf.timing.resample_to_uniform_time(power_doppler, step=step)
    task = cf.timing.resample_to_uniform_time(
        xr.DataArray(task, dims="time", coords={"time": timestamps}),
        start=float(power_doppler.time[0]),
        stop=float(power_doppler.time[-1]),
        step=step,
        method="nearest",
    )
    return power_doppler, task


def preprocess(power_doppler, task):
    """Preprocess as in the paper, in percent of the mean at rest.

    Rigid motion correction (about 12 s), spatial smoothing, a moving average over
    6 frames, then scaling to the mean of the rest blocks.

    Parameters
    ----------
    power_doppler, task : xarray.DataArray
        From `load_recording`.

    Returns
    -------
    (time, k, j, i) xarray.DataArray
        Power Doppler in percent of its mean at rest.
    """
    registered = power_doppler.fusi.register.volumewise(learning_rate=1.0)
    smoothed = cf.spatial.smooth_volume(registered, fwhm=0.471)
    filtered = smoothed.rolling(time=6, min_periods=1).mean()
    return 100 * filtered / filtered.where(task == 0).mean("time")


def task_events(task):
    """Turn the task signal into an events table for the GLM.

    Parameters
    ----------
    task : (time,) xarray.DataArray
        From `load_recording`.

    Returns
    -------
    pandas.DataFrame
        One row per task block: onset, duration (s) and trial_type "task".
    """
    times = task.time.values
    step = float(times[1] - times[0])
    edges = np.diff(np.r_[0.0, task.values, 0.0])
    starts = np.flatnonzero(edges == 1.0)
    stops = np.flatnonzero(edges == -1.0)
    stop_times = np.r_[times, times[-1] + step][stops]
    return pd.DataFrame(
        {
            "onset": times[starts],
            "duration": stop_times - times[starts],
            "trial_type": "task",
        }
    )
