import numpy as np

def svd(A: list) -> dict:
    """
    Returns a dictionary containing float64 arrays U, s, and Vt.
    """
    U, s, Vh = np.linalg.svd(A, full_matrices=False)

    return {
        "U" : U, 
        "s" : s,
        "Vt" : Vh
    }