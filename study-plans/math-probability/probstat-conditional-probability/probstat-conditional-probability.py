def conditional_probability(p_a: float, p_b: float, p_a_and_b: float) -> list:
    """
    Returns both conditional probabilities in the required order. Rounding to four decimals is optional.
    """
    return [
        (p_a_and_b) / (p_b),
        (p_a_and_b) / (p_a)
    ]