from dmd import DMD
from simulation import cylinder_data

if __name__ == "__main__":
    X, X_clean = cylinder_data(seed=67)
    dmd = DMD(X, X_clean)
