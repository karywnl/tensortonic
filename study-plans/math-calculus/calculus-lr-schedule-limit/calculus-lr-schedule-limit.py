def lr_schedule_analysis(alpha_0: float, k: float) -> dict:
    """
    Returns the schedule limit and two convergence results.
    """
    return {
        "limit": 0.0 if k > 0.0 else float(alpha_0),
        "sum_diverges": bool(alpha_0 > 0.0),
        "sum_sq_converges": bool(k > 0.0 or alpha_0 == 0.0),
    }