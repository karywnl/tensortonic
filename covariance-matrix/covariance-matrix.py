import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.array(X, dtype=np.float64)
    N = len(X)
    mu = np.mean(X, axis=0)

    cov = (1 / (N-1)) * ((X - mu).T @ (X - mu))
    return cov