def vanilla_gradient_descent(x0: float, y0: float, lr: float, n_iters: int) -> dict:
    """
    Returns the trajectory, final point, and final function value.
    """
    f = lambda x, y : (x ** 2) + 3 * (y ** 2)
    df = lambda x, y : [ 2 * x, 6 * y ]
    
    traj = [[x0, y0]]
    for i in range(n_iters):
        old = traj[i]
        new = np.add(old, np.multiply(-lr, df(old[0], old[1])))
        traj.append(new)

    return {
        "trajectory" : traj,
        "final_point" : traj[-1],
        "final_value" : f(traj[-1][0], traj[-1][1])
    }
    
    
    