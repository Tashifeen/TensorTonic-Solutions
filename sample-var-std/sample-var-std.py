import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.asarray(x, dtype=float)
    
    # Find variance
    n = len(x)
    mean = x.mean()
    variance = (1/(n-1)) * sum(((x[i] - mean)**2) for i in range(n))
    
    # Find standard deviation
    standard_dev = np.sqrt(variance)
    return {
        "variance": variance,
        "standard_deviation": standard_dev
    }