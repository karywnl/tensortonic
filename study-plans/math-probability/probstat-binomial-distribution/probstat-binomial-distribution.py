from math import comb

def binomial_distribution(n: int, p: float, threshold: int) -> dict:
    """
    Returns the PMF, mean, variance, and probability at least threshold.
    """
    mean = n * p
    variance = n * p * (1-p)
    pmf = []
    for i in range(n+1):
        k = i
        coeff = comb(n, k)
        prob = coeff * (p ** k) * ((1-p) ** (n-k))
        pmf.append(prob)

    prob_at_least = sum(pmf[threshold:])
        

    return {
        "mean" : mean,
        "pmf" : pmf,
        "prob_at_least" : prob_at_least, 
        "variance" : variance
    }
        
        
