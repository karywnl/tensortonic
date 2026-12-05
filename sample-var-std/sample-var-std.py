import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x = np.array(x, dtype=np.float64)
    var = (1/(len(x) - 1)) * np.sum((x - np.mean(x)) ** 2)

    return {
        "variance" : var,
        "standard_deviation" : np.sqrt(var)
    }