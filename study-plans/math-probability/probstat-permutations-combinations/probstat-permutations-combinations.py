import math

def perms_and_combs(n: int, r: int) -> list:
    """
    Returns permutations, combinations, and n factorial as integers.
    """
    p = math.factorial(n) // math.factorial(n-r)
    c = p // math.factorial(r)
    f = math.factorial(n)

    return [p, c, f]