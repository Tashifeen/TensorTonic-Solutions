import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    """
    X = np.asarray(x, dtype=float)
    Y = np.asarray(y, dtype=float)
    N = len(X)

    d = np.sqrt(sum(((x[i] - y[i])**2) for i in range(0, N)))
    return d """
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    difference = x - y
    return float(np.sqrt(np.sum(difference ** 2)))