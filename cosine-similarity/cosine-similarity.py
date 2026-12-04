import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a = np.array(a, dtype=np.float64)
    b = np.array(b, dtype=np.float64)
    num = np.dot(a, b)
    dem = np.linalg.norm(a) * np.linalg.norm(b)

    return num / dem if dem != 0 else 0.0