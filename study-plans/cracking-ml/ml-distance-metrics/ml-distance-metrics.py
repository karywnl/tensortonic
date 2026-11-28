import math
import numpy as np

def distance_metric(x: list, y: list, metric: str, p: float = 2) -> float:
    """
    Returns the selected distance as a rounded float.
    """
    x = np.array(x)
    y = np.array(y)

    if metric == 'euclidean':
        return np.sqrt(np.sum((x-y) ** 2))
    elif metric == 'manhattan':
        return np.sum(np.abs(x-y))
    elif metric == 'cosine':
        num = np.dot(x, y)
        dem = (np.linalg.norm(x)) * (np.linalg.norm(y))
        # return np.divide(num, dem, where=dem!=0)
        if dem == 0:
            return 0.0
        return 1.0 - (num / dem)
    elif metric == 'chebyshev':
        return np.max(np.abs(x-y))
    else:
        return np.linalg.norm(x-y, ord=p)