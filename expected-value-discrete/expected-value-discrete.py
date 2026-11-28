import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    X = np.asarray(x, dtype=float)
    p = np.asarray(p, dtype=float) # Newly added
    # E = 0
    
    # n = len(X)
    # for i in range(n):
    #     E += X[i]*p[i]
    #return E
    return float(np.dot(x, p))