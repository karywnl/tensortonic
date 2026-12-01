from math import exp
import numpy as np

def exponential_distribution(lam: float, t: float) -> dict:
    """
    Returns the PDF, CDF, survival probability, mean, and variance.
    """
    mean = 1/lam
    vairance = 1/(lam**2)
    pdf = lam * np.exp(-lam * t)
    survival = np.exp(-lam * t)
    cdf = 1 - survival

    return {
        "cdf" : cdf,
        "mean" : mean, 
        "pdf" : pdf, 
        "survival" : survival,
        "variance" : vairance
    }
