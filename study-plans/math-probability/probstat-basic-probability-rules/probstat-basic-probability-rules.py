def basic_probability(p_a: float, p_b: float, p_a_and_b: float) -> list:
    """
    Returns four probability values in the required order. Rounding them to four decimals is optional.
    """
    p_aub = p_a + p_b - p_a_and_b
    p_ac = 1 - p_a
    p_bc = 1 - p_b
    p_anbc = p_a - p_a_and_b 

    return [p_aub, p_ac, p_bc, p_anbc]