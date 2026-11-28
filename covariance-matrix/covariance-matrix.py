import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    X = np.asarray(X, dtype=float)
    N = len(X)
    # Calaculate centrered matrix
    X_c = X - np.mean(X, axis=0)
    # Compute sample covariance matrix
    S = (np.transpose(X_c) @ X_c) / (N - 1)
    return S