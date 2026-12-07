"""Precompute the beamformed IQ maps of the IQ hands-on slide.

The slide lets the audience switch between measures and SVD cutoffs instantly, which
needs every map in advance: about 15 min of SVDs, too slow to run in the deck. Run
`just iq-maps` from the repository root; the slide loads `IQ_MAPS_PATH`.
"""

import shutil
import time
from pathlib import Path

import confusius as cf
import dask
import xarray as xr
from threadpoolctl import threadpool_limits

IQ_MAPS_PATH = Path("data/iq_maps.zarr")
MEASURES = ("B-mode", "Power Doppler", "Blood velocity", "Tissue velocity")


def _doppler_maps(iq, cutoff):
    """Lazy power Doppler (dB), blood velocity (mm/s) and tissue velocity (µm/s)."""
    return (
        iq.fusi.iq.process_to_power_doppler(low_cutoff=cutoff)
        .mean("time")
        .fusi.scale.db(),
        iq.fusi.iq.process_to_axial_velocity(low_cutoff=cutoff).mean("time") * 1e3,
        # Absolute value first, so opposite motions do not cancel out. A cutoff of 0
        # keeps every component: no filtering.
        abs(iq.fusi.iq.process_to_axial_velocity(high_cutoff=cutoff or None)).mean(
            "time"
        )
        * 1e6,
    )


def compute_iq_maps(n_frames=9000, max_cutoff=150):
    """Compute time-averaged IQ maps for every measure and SVD cutoff.

    Parameters
    ----------
    n_frames : int, default: 9000
        Number of IQ frames from the start of the sample recording (500 Hz).
    max_cutoff : int, default: 150
        Largest SVD cutoff. Cutoffs run from 0 to `max_cutoff`.

    Returns
    -------
    (measure, cutoff, k, j, i) xarray.DataArray
        Maps in float32: B-mode and power Doppler in dB, blood velocity in mm/s,
        tissue velocity in µm/s. B-mode does not depend on the cutoff and is
        repeated along it.
    """
    print(f"Downloading {n_frames} IQ frames...", flush=True)
    iq = cf.datasets.fetch_sample_beamformed_iq().isel(time=slice(0, n_frames))
    iq = iq.compute()

    cutoffs = range(max_cutoff + 1)
    doppler = []
    start = time.monotonic()
    # Dask runs the processing windows in parallel: one BLAS thread per task avoids
    # oversubscription (about 3x faster).
    with threadpool_limits(limits=1, user_api="blas"):
        bmode = iq.fusi.iq.process_to_bmode().mean("time").fusi.scale.db(factor=20)
        bmode = bmode.compute()
        for done, cutoff in enumerate(cutoffs, start=1):
            doppler.append(dask.compute(*_doppler_maps(iq, cutoff)))
            elapsed = time.monotonic() - start
            left = elapsed / done * (len(cutoffs) - done)
            print(
                f"cutoff {cutoff}/{max_cutoff}  {elapsed / 60:.1f} min elapsed  "
                f"~{left / 60:.1f} min left",
                flush=True,
            )

    per_measure = [[bmode] * len(cutoffs)] + [
        [maps[index] for maps in doppler] for index in range(3)
    ]
    stacks = [xr.concat(maps, dim="cutoff") for maps in per_measure]
    return (
        xr.concat(stacks, dim="measure")
        .assign_coords(measure=list(MEASURES), cutoff=list(cutoffs))
        .astype("float32")
        .rename("iq_maps")
    )


def save_iq_maps(maps, path=IQ_MAPS_PATH):
    """Save maps to `path`, replacing any previous maps only once the write is done.

    Parameters
    ----------
    maps : xarray.DataArray
        Maps from `compute_iq_maps`.
    path : pathlib.Path, default: IQ_MAPS_PATH
        Zarr store to write.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_suffix(".partial.zarr")
    shutil.rmtree(partial, ignore_errors=True)
    cf.save(maps, partial)
    # An interrupted run keeps the previous maps.
    shutil.rmtree(path, ignore_errors=True)
    partial.rename(path)


if __name__ == "__main__":
    save_iq_maps(compute_iq_maps())
    print(f"Saved {IQ_MAPS_PATH}")
