import numpy as np

def gradient_check_product_chain(
    a: float,
    b: float,
    c: float,
    f: float,
    h: float,
) -> tuple[float, list, list, float]:
    """
    Returns loss, analytic gradients, numerical gradients, and maximum error.
    """

    L = lambda a, b, c, f : (a * b + c) * f

    analytic_grad = [
        b * f,
        a * f,
        f,
        (a * b + c)
    ]

    numerical_grad = [
        (L(a+h, b, c, f) - L(a, b, c, f)) / h,
        (L(a, b+h, c, f) - L(a, b, c, f)) / h,
        (L(a, b, c+h, f) - L(a, b, c, f)) / h,
        (L(a, b, c, f+h) - L(a, b, c, f)) / h
    ]

    error = np.max(np.abs(np.subtract(analytic_grad, numerical_grad)))

    return [
        L(a, b, c, f),
        analytic_grad, 
        numerical_grad, 
        error
    ]
    
