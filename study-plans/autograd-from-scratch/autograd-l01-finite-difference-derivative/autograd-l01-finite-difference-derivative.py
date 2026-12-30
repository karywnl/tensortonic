import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """
    def func(a):
        val = 0
        for i in range(len(coefficients)):
            val += coefficients[i] * (a ** i)
        return val

    
    return [
        func(x), 
        func(x+h), 
        (func(x+h) - func(x)) / h
    ]