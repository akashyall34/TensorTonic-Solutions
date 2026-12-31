def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    # Write code here
    x_t = 0
    
    def derivative(x: float, a: float, b: float):
        return (2*a*x) + b

    for i in range(steps):
        x_t = x0 - (lr*derivative(x0, a, b))
        x0 = x_t

    return x_t