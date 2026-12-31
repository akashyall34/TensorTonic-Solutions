def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    # original value
    d = a*b + c

    # partial derivate a
    a_partial = (((a+h)*b + c)-d)/h

    # partial derivate b
    b_partial = ((a*(b+h) + c)-d)/h

    # partial derivate c
    c_partial = ((a*b + (c+h))-d)/h

    return (d, a_partial, b_partial, c_partial)
