"""The resting-state connectivity of the hands-on slides: Pepe, Mariani et al. (2026).

Sedated mice, imaged transcranially in 4 coronal planes (Bregma to Bregma - 3 mm) every
2.4 s (https://doi.org/10.64898/2026.02.05.704055). The dataset's `registered`
derivative is skull-stripped and registered to a common space, but not denoised. Its
`Params` derivative has a parcellation, a template and masks on the same grid.

The slides show averages over 42 mice: about 10 min of preprocessing, too slow to run
in the deck. Run `just rest-fc` from the repository root; the slides load
`REST_FC_PATH`. `pepe-mariani-analyses/` compares this preprocessing with the
authors'.
"""

import warnings
from multiprocessing import Pool
from pathlib import Path

import confusius as cf
import numpy as np
import pandas as pd
import xarray as xr

# The 42 recordings that passed the authors' quality control: those of the
# `preprocessed` derivative.
SUBJECTS = [
    "cp230328a",
    "cp230328b",
    "cp230329a",
    "cp230329b",
    "cp230330a",
    "cp230331a",
    "cp230331b",
    "cp230405a",
    "cp230405b",
    "cp230405c",
    "cp230406b",
    "cp230412a",
    "cp230412c",
    "cp230413a",
    "cp230413b",
    "cp230413d",
    "cp230414a",
    "cp230414b",
    "cp230414c",
    "cp230415a",
    "cp230415b",
    "cp230417a",
    "cp230417b",
    "cp230418a",
    "cp230419a",
    "cp230420a",
    "cp230421a",
    "cp230424a",
    "cp230424b",
    "cp230504b",
    "cp230505b",
    "cp230509a",
    "cp230509b",
    "cp230509c",
    "cp230510a",
    "cp230510b",
    "cp230510c",
    "cp230511b",
    "cp230511c",
    "cp230512a",
    "cp230512b",
    "cp230515b",
]

REST_FC_PATH = Path("data/rest_fc.npz")
TR = 2.4
# When each chunk is acquired within a volume, from the authors' slice-timing code.
# The sidecars' DelayAfterTrigger say 0, 0.6, 1.2, 1.8 s, which is the wrong order
# (confusius-tools/confusius-datasets#1).
DELAYS = np.array([1.2, 0.6, 1.8, 0.0])

# Seeds: right-hemisphere parcels, merged into Allen parent regions. Primary visual
# cortex is left out: it lies mostly behind the last plane.
SEEDS = {
    "Barrel cortex": ["SSp-bfd"],
    "Motor cortex": ["MOp"],
    "Retrosplenial cortex": ["RSPd", "RSPv", "RSPagl"],
    "Striatum": ["STRd"],
    "Hippocampus": ["CA", "DG"],
    "Thalamus": ["DORsm", "DORpm"],
}


def _params():
    root = cf.datasets.fetch_pepe_mariani_2026(datasets="Params", print_citation=False)
    return root / "derivatives" / "Params"


def load_atlas():
    """Load the parcellation, its regions, a template and a brain mask.

    Returns
    -------
    labels : (k, j, i) xarray.DataArray
        Parcellation of each hemisphere into 54 regions.
    regions : pandas.DataFrame
        One row per label: acronym, side, meta-region and network, indexed by label.
    template : (k, j, i) xarray.DataArray
        Allen template, as a background for maps.
    brain : (k, j, i) xarray.DataArray
        Allen brain mask.
    """
    params = _params()
    parcellation = next((params / "angio/parcellations").glob("*Unilateral*.nii.gz"))
    labels = cf.load(parcellation).astype(int)
    regions = pd.read_csv(
        parcellation.with_suffix("").with_suffix(".csv"), index_col=0
    ).set_index("parcel_ids")
    regions["side"] = regions["side"].str.removeprefix("unilateral")
    template = cf.load(next((params / "fusi/volume").glob("*AllenTemplate*.nii.gz")))
    brain = labels.copy(
        data=cf.load(next((params / "fusi/volume").glob("*AllenMask*.nii.gz"))).values
        > 0
    )
    return labels, regions, template, brain


def seed_labels(labels, regions):
    """Each seed of `SEEDS`, in the plane where it is largest.

    Returns
    -------
    (k, j, i) xarray.DataArray
        Seed `n` of `SEEDS` (from 1) is labelled `n`, the rest 0.
    """
    side = regions[regions.side == "Right"]
    seeds = xr.zeros_like(labels)
    for n, acronyms in enumerate(SEEDS.values(), start=1):
        mask = labels.isin(side.index[side.acro.isin(acronyms)].to_numpy())
        plane = int(mask.sum(("j", "i")).argmax("k"))
        seeds = seeds.where(~(mask & (labels.k == plane)), n)
    return seeds


def load_recording(subject):
    """Download a recording's registered chunks if needed, and load them.

    Returns
    -------
    (time, pose, k, j, i) xarray.DataArray
        Power Doppler of the 4 planes, with each plane's acquisition times.
    """
    root = cf.datasets.fetch_pepe_mariani_2026(
        datasets="registered", subjects=subject, print_citation=False
    )
    session = next((root / "derivatives/registered" / f"sub-{subject}").glob("ses-*"))
    # Two mice were recorded twice; the authors kept the last run.
    first = max(session.glob("*chunk-0_*_pwd.nii.gz"))
    power_doppler = cf.load(session / first.name.replace("chunk-0", "chunk-{chunk}"))
    times = np.arange(power_doppler.sizes["time"])[:, None] * TR + DELAYS
    attrs = {
        "units": "s",
        "volume_acquisition_reference": "start",
        "volume_acquisition_duration": TR / len(DELAYS),
    }
    return power_doppler.assign_coords(time=(("time", "pose"), times, attrs)).compute()


def preprocess(power_doppler):
    """Denoise a recording with ConfUSIus, all planes together.

    aCompCor (5 components, white matter and CSF), band-pass 0.01-0.1 Hz, in-plane
    smoothing (FWHM 0.3 mm), slice-timing correction, then the first 5 and last 2
    minutes dropped, as in Pepe, Mariani et al. (2026), without their despiking.

    Returns
    -------
    (time, k, j, i) xarray.DataArray
        The 4 planes, on the parcellation's grid.
    """
    params = _params() / "fusi/slice_wise/pose_templates"
    noise = np.stack(
        [
            cf.load(next(params.glob(f"*WMCSF*chunk-{pose}_*"))).values > 0
            for pose in range(power_doppler.sizes["pose"])
        ]
    )
    # The masks' headers give 110 um steps along y, but they share the data's grid.
    noise_mask = power_doppler.isel(time=0, drop=True).copy(data=noise)
    acompcor = cf.signal.compute_compcor_confounds(
        power_doppler, noise_mask=noise_mask, n_components=5, detrend=True
    )
    with warnings.catch_warnings():
        # Regressing the same confounds from every plane is the point here.
        warnings.filterwarnings("ignore", "signals have a 'pose' dimension")
        cleaned = cf.signal.clean(
            power_doppler, confounds=acompcor, low_cutoff=0.01, high_cutoff=0.1
        )
    smoothed = cf.spatial.smooth_volume(cleaned, fwhm={"j": 0.3, "i": 0.3})
    corrected = cf.multipose.correct_slice_timings(smoothed, method="cubic")
    corrected = corrected.isel(time=slice(125, -50))
    # Chunk p is plane k = p of the parcellation's grid.
    volume = corrected.isel(k=0).transpose("time", "pose", "j", "i").values
    return xr.DataArray(
        volume, dims=("time", "k", "j", "i"), coords=labels_grid().coords
    ).assign_coords(time=corrected.time)


def labels_grid():
    params = _params() / "angio/parcellations"
    return cf.load(next(params.glob("*Unilateral*.nii.gz")))


def subject_fc(subject):
    """Preprocess one recording, then compute its connectivity.

    Returns
    -------
    matrix : (region, region) numpy.ndarray
        Correlations between the regions of `load_atlas`, in their order.
    maps : (seed, k, j, i) numpy.ndarray
        Correlation of each seed of `SEEDS` with every voxel.
    """
    labels, regions, _, _ = load_atlas()
    power_doppler = preprocess(load_recording(subject))
    signals = power_doppler.vd.extract_with_labels(labels).sel(region=regions.index)
    matrix = cf.connectivity.ConnectivityMatrix().fit_transform([signals])[0]
    mapper = cf.connectivity.SeedBasedMaps(seed_masks=seed_labels(labels, regions))
    maps = mapper.fit(power_doppler).maps_.sel(region=range(1, len(SEEDS) + 1))
    return np.asarray(matrix), maps.values


def fisher_mean(correlations):
    """Average correlations through Fisher's z, so that strong ones are not
    underweighted."""
    return np.tanh(np.arctanh(np.clip(np.asarray(correlations), -0.999, 0.999)).mean(0))


def compute_group_fc(processes=2):
    """Run `subject_fc` on every mouse of `SUBJECTS`.

    Parameters
    ----------
    processes : int, default: 2
        Mice preprocessed at once. Each needs about 4.5 GB of memory.

    Returns
    -------
    matrices : (subject, region, region) numpy.ndarray
        Each mouse's correlation matrix.
    maps : (seed, k, j, i) numpy.ndarray
        Seed maps averaged over mice with `fisher_mean`, 0 outside the brain.
    """
    with Pool(processes) as pool:
        matrices, maps = zip(*pool.imap(subject_fc, SUBJECTS))
    *_, brain = load_atlas()
    # Skull-stripped voxels have no signal, hence no correlation.
    return np.array(matrices), np.nan_to_num(fisher_mean(maps)) * brain.values


if __name__ == "__main__":
    matrices, maps = compute_group_fc()
    REST_FC_PATH.parent.mkdir(parents=True, exist_ok=True)
    np.savez(REST_FC_PATH, matrices=matrices, maps=maps)
    print(f"Saved {REST_FC_PATH}")
