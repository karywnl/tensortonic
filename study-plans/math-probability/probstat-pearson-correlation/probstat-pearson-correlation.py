import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the float64 feature-correlation matrix.
    """
    X = np.array(X, dtype=np.float64)

    return np.corrcoef(X, rowvar=False)