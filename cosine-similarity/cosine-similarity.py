import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    ans  = 0
    
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    # Split between num and den to avoid div by 0
    num = float(np.dot(a, b))
    den = float((np.linalg.norm(a) * np.linalg.norm(b)))
    if den != 0:
        ans = num / den
    return ans

import numpy as np

def dot_product(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    return float(np.dot(x, y))
