"""
Re = 100 flow past a cylinder 

https://github.com/dynamicslab/databook_python/tree/master/DATA
"""
import os
import urllib.request

import numpy as np
from scipy.io import loadmat

DATA_URL = ("https://github.com/dynamicslab/databook_python/raw/refs/heads/"
            "master/DATA/VORTALL.mat")
DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "data", "VORTALL.mat")
NY, NX = 199, 449  # each column reshapes (Fortran order) to a 199 x 449 grid


def load_cylinder():
    """Clean vorticity snapshots, shape (89351, 151)."""
    if not os.path.exists(DATA_PATH):
        os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
        print(f"downloading {DATA_URL} ...")
        urllib.request.urlretrieve(DATA_URL, DATA_PATH)
    return loadmat(DATA_PATH)["VORTALL"]


def add_noise(X, level=0.2, seed=0):
    """Gaussian noise with std = level * RMS(X)."""
    rng = np.random.default_rng(seed)
    return X + level * np.sqrt(np.mean(X ** 2)) * rng.standard_normal(X.shape)


def to_grid(x):
    """Snapshot column -> (199, 449) image."""
    return np.real(x).reshape(NY, NX, order="F")


def cylinder_data(noise=0.2, seed=0):
    """Returns noisy and clean snapshots."""
    X_clean = load_cylinder()
    Xn = add_noise(X_clean, noise, seed)
    return Xn, X_clean


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    X, X_clean = cylinder_data()

    lim = 0.5 * np.abs(X_clean[:, 0]).max()
    fig, axes = plt.subplots(2, 1, figsize=(8, 6))
    axes[0].imshow(to_grid(X_clean[:, 0]), cmap="RdBu_r", vmin=-lim, vmax=lim)
    axes[0].set_title("Clean vorticity, snapshot 0")
    axes[1].imshow(to_grid(X[:, 0]), cmap="RdBu_r", vmin=-lim, vmax=lim)
    axes[1].set_title("With 20% noise")
    for ax in axes:
        ax.axis("off")
    fig.tight_layout()
    plt.show()
