import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    # Write code here
    M = np.array(A, dtype=np.float64)
    n = M.shape[0]
    aug = np.hstack([M, np.eye(n)])

    for col in range(n):
        pivot = col + np.argmax(np.abs(aug[col:, col]))
        if abs(aug[pivot, col]) < 1e-12:
            return None

        aug[[col, pivot]] = aug[[pivot, col]]
        aug[col] /= aug[col, col]
        for row in range(n):
            if row != col:
                fac = aug[row, col]
                aug[row] -= fac * aug[col]

    return aug[:, n:]
    
    
    
    