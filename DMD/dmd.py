import numpy as np

class DMD():
    def __init__(self, X, X_clean=None):
        # TODO : Implement initialization slicing to create X and Y that augment X
        self.Y = X
        self.X_clean = X_clean

    def dmd(self, r=None):
        """Exact DMD (Schmid 2010)"""
        # TODO : Implement the naive DMD algorithm
        # TODO : Implement the SVD truncation to rank r if r is provided
        # TODO : Extension: use randomized SVD to speed up the computation
        pass

    def procrustes_dmd(self, r=None):
        # TODO : Adapt the DMD algorithm to find the best orthogonal matrix that maps X to Y
        """Physics Informed DMD (Baddoo 2021)"""
        pass

    def res_dmd_filter(self, r=None):
        """Residual DMD (Colbrook 2022)"""
        pass

