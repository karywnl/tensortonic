import numpy as np
from scipy.stats import norm

def clt_confidence_interval(data: list, confidence: float) -> list:
    """
    Returns the sample mean, standard error, and confidence-interval endpoints.
    """
    data = np.array(data, dtype=np.float64)
    sample_mean = data.mean()
    standard_error = np.std(data, ddof=1)/np.sqrt(len(data))
    z = norm.ppf((1 + confidence) / 2)
    lower_endpoint = sample_mean - (z * standard_error)
    upper_endpoint = sample_mean + (z * standard_error)

    return [
        sample_mean, 
        standard_error, 
        lower_endpoint, 
        upper_endpoint
    ]
     