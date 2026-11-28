import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Find pmf
    pmf = math.comb(n, k) * (p**k) * ((1-p)**(n-k))

    # Find cdf
    cdf = 0
    for i in range(k+1): # P(X <= k)
        cdf += math.comb(n, i) * (p**i) * ((1-p)**(n-i))
    
    return {
        "pmf": pmf,
        "cdf": cdf
    }