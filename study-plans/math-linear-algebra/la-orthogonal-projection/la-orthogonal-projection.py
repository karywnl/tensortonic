import numpy as np

def projection_matrix(A: list) -> np.ndarray:
    """
    Returns the float64 projector onto the column space of A.
    """
    A = np.array(A, dtype=np.float64)

    return A @ np.linalg.solve(A.T @ A, A.T)