import numpy as np

def knn_distance(X_train: list, X_test: list, k: int) -> np.ndarray:
    """
    Returns a NumPy array with shape (n_test, k).
    """
    # Write code here
    train = np.array(X_train)
    test = np.array(X_test)

    if train.ndim == 1:
        train = train.reshape(-1, 1)
        test = test.reshape(-1, 1)

    dist = np.linalg.norm(test[:, np.newaxis, :] - train[np.newaxis, :, :], axis=-1)
    if len(X_train) > k:
        return np.argsort(dist)[:, :k]
    else:
        res = np.full((1, k), -1)
        res[:, :len(X_train)] = np.argsort(dist)[:, :k]
        return res