"""The naked mole-rat of the registration hands-on: Khallaf et al. (2026).

Adapted from the ConfUSIus example "First-level GLM analysis of fUSI data"
(docs/examples/07_glm/01_first_level.py). A naked mole-rat is imaged in 3D during
olfactory stimulation (https://doi.org/10.1038/s41586-026-10772-5). The slides
register the mean of a recording to a template of the mouse brain.
"""

import warnings

import confusius as cf
import numpy as np

# From the mole-rat to the template of Pepe, Mariani et al. (2026), in mm: a coarse
# alignment done by hand with the transform tool of napari, then copied from the
# layer. Its inverse starts the registration.
NAPARI_TRANSFORM = np.array(
    [
        [7.96845195e-01, 1.42854004e-01, -3.83286557e-04, 2.48554433e01],
        [-1.12364739e-01, 8.50118815e-01, -7.18591162e-05, 3.43594205e01],
        [3.26392590e-04, 3.23725114e-04, 1.00007398e00, 6.61602528e00],
        [0.0, 0.0, 0.0, 1.0],
    ]
)


def load_recording(path):
    """Load a recording of the dataset, in the spatial convention of ConfUSIus.

    The files of the dataset differ from the convention in three ways. Their voxel
    axes are (depth, elevation, lateral), not (elevation, depth, lateral). Their depth
    axis points to the probe. Their sform world space is not in millimetres.

    Parameters
    ----------
    path : str or pathlib.Path
        A `pwd.nii` file of the dataset.

    Returns
    -------
    (time, k, j, i) xarray.DataArray
        Power Doppler, with world coordinates in millimetres: elevation on z, depth
        on y (away from the probe) and lateral on x.
    """
    with warnings.catch_warnings():
        # The dataset has no FrameAcquisitionDuration: not needed here.
        warnings.filterwarnings(
            "ignore", message="fUSI-BIDS validation warning", category=UserWarning
        )
        recording = cf.load(path)

    # The names of the voxel axes are fixed: build a new array with k and j swapped.
    # The values do not move, and each axis keeps its column of the affine.
    swap_kj = np.eye(4)[[1, 0, 2, 3]]
    recording = cf.create_voxeldata(
        recording.values,
        dims=tuple({"k": "j", "j": "k"}.get(dim, dim) for dim in recording.dims),
        time=recording.time,
        voxel_to_world=recording.vd.voxel_to_world @ swap_kj,
        affines=recording.vd.affines,
        units=recording.vd.world_units,
        attrs=recording.attrs,
        name=recording.name,
    )
    # The qform world space is metric, but with elevation on x, depth on z and
    # lateral on y: turn the world axes to z, y and x.
    recording = recording.vd.apply("world_to_qform")
    turn = np.zeros((4, 4))
    turn[0, 2] = turn[1, 0] = turn[2, 1] = turn[3, 3] = 1
    recording = recording.vd.apply(turn)
    # The swap of k and j made a reflection: the flip of x removes it. The flips of y
    # and z point the depth away from the probe and match the atlas.
    recording = recording.vd.flip("x").vd.flip("y").vd.flip("z")
    return recording.vd.convert_world_units("mm")
