import numpy as np

def gradient_descent_step(values: list, gradients: list, learning_rate: float) -> tuple[list, float]:
    """
    Returns a fresh list of updated values and the predicted objective change.
    """
    new_values = np.subtract(values, np.multiply(learning_rate, gradients))
    L_pred = np.dot(gradients, np.subtract(new_values, values))

    return [
        new_values, 
        L_pred
    ]