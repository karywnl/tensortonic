import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    # Write code here
    y = np.array(y)
    n = y.shape[0]
    k = np.max(y) + 1 if num_classes is None else num_classes
    result = np.zeros((n, k))

    for i in range(n):
        result[i][y[i]] = 1

    return result