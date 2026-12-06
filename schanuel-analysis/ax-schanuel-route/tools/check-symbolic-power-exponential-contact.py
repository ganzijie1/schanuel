from math import floor

from sympy import exp, factorial, series, symbols


t, a, b, lam, mu, eta, c = symbols("t a b lam mu eta c", nonzero=True)


def trunc(expr, order=20):
    return series(expr, t, 0, order).removeO().expand()


def order_at_zero(expr, bound=20):
    polynomial = trunc(expr, bound)
    for q in range(bound):
        if polynomial.coeff(t, q) != 0:
            return q
    raise AssertionError("increase truncation bound")


def check_line():
    pullback = trunc(b * (exp(t) - 1) - lam * t, 12)
    assert pullback.coeff(t, 1) == b - lam
    assert pullback.coeff(t, 2) == b / 2
    assert order_at_zero(pullback.subs(lam, 2 * b)) == 1
    tangent = pullback.subs(lam, b)
    assert order_at_zero(tangent) == 2
    for power in range(1, 5):
        assert order_at_zero(tangent**power) == 2 * power


def check_parabola():
    pullback = trunc(b * (exp(t) - 1) - lam * t - mu * t**2, 16)
    assert pullback.coeff(t, 1) == b - lam
    assert pullback.coeff(t, 2) == b / 2 - mu
    assert order_at_zero(pullback.subs({lam: 2 * b, mu: b})) == 1
    assert order_at_zero(pullback.subs({lam: b, mu: b})) == 2
    osculating = pullback.subs({lam: b, mu: b / 2})
    assert order_at_zero(osculating) == 3
    assert osculating.coeff(t, 3) == b / factorial(3)
    for power in range(1, 4):
        assert order_at_zero(osculating**power) == 3 * power


def check_complete_intersection_minimum_contact():
    # A curve in A^3 cut out by two smooth hypersurfaces.  Along
    # (a+t,b*exp(t),c*exp(2t)), make the first normal tangent (order 2)
    # and the second normal generic (order 1).
    g1 = trunc(b * (exp(t) - 1) - b * t, 16)
    g2 = trunc(c * (exp(2 * t) - 1) - eta * t, 16).subs(eta, 3 * c)
    assert order_at_zero(g1) == 2
    assert order_at_zero(g2) == 1
    for power in range(1, 6):
        orders = [order_at_zero(g1**u * g2 ** (power - u), 30)
                  for u in range(power + 1)]
        assert orders == [power + u for u in range(power + 1)]
        assert min(orders) == power


def check_local_differential_power_model():
    # In a smooth normal coordinate u, (u)^<T>=(u)^T.  The derivatives
    # below verify the sharp inclusion/exclusion witnesses.
    u = symbols("u")
    for power in range(1, 7):
        f = u**power
        for derivative_order in range(power):
            derivative = f.diff(u, derivative_order)
            assert derivative.subs(u, 0) == 0
        witness = (u ** (power - 1)).diff(u, power - 1)
        assert witness.subs(u, 0) == factorial(power - 1)


def check_degree_window_ratios():
    for degree_cap in (8, 16, 32, 64):
        dimension = (degree_cap + 1) ** 2
        line_tangent_window = 2 * degree_cap
        parabola_window = 3 * floor(degree_cap / 2)
        assert line_tangent_window < dimension
        assert parabola_window < dimension
        assert line_tangent_window / dimension <= 2 / degree_cap
        assert parabola_window / dimension <= 3 / (2 * degree_cap)


if __name__ == "__main__":
    check_line()
    check_parabola()
    check_complete_intersection_minimum_contact()
    check_local_differential_power_model()
    check_degree_window_ratios()
    print("PASS: symbolic powers force T times leaf contact, not a quadratic window")
