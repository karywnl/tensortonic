def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    def d(a, b, c):
        return a * b + c

    return [
        d(a, b, c),
        (d(a+h, b, c) - d(a, b, c)) / h,
        (d(a, b+h, c) - d(a, b, c)) / h,
        (d(a, b, c+h) - d(a, b, c)) / h
    ]
    