from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x = np.array(x, dtype=np.float64)
    mean = np.mean(x)
    median = np.median(x)
    values, counts = np.unique(x, return_counts=True)
    mode = values[np.argmax(counts)]
    return {
        "mean" : mean, 
        "median" : median, 
        "mode" : mode
    }