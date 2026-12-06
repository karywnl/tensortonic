import numpy as np
import math

def percentiles(x: list, q: list) -> np.ndarray:
    """
    Returns a NumPy array of percentiles.
    """
    # Write code here
    x = np.sort(np.array(x))
    res = np.zeros(len(q))
    n = len(x)
    
    for i in range(len(q)):
        r = (q[i]/100) * (n-1)
        l, u = math.floor(r), math.ceil(r)
        w = r - l
        p = x[l] + w * (x[u] - x[l])
        res[i] = p

    return res