import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns sample variance and standard deviation as Python floats.
    """
    var = np.var(np.array(x), ddof=1)
    return {
        "variance" : var, 
        "std_dev" : np.sqrt(var)
    }