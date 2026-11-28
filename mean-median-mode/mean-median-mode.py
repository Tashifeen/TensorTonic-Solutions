from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Initialse dictionary
    stats = {"mean": 0, "median": 0, "mode": 0}
    # Turn x into a matrix
    X = np.asarray(x, dtype=float)
    
    # Find mean, median
    stats["mean"] = np.mean(X)
    stats["median"] = np.median(X)

    # Find mode
    counts = Counter(x) # returns dict
    highest_frequency = max(counts.values())
    stats["mode"] = min(value for value, count in counts.items() if count == highest_frequency)
    return stats