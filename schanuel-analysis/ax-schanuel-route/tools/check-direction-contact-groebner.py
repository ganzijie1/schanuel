from sympy import QQ, groebner, symbols


x, m, u, v = symbols("x m u v")


def inconsistent(polynomials, variables):
    basis = groebner(polynomials, *variables, domain=QQ.frac_field(x, m))
    return any(polynomial.as_expr() == 1 for polynomial in basis.polys)


def check_line_all_orders():
    first_jet = v - m * u
    # Projective chart u=1 contains the unique direction [1:m].
    basis = groebner([first_jet, u - 1], v, u, domain=QQ.frac_field(m))
    assert basis.reduce(v - m)[1] == 0
    # All higher directional derivatives of a linear equation vanish.
    assert not inconsistent([first_jet, u - 1], (v, u))


def check_parabola_order_two_is_projectively_empty():
    first_jet = v - 2 * x * u
    second_jet = -2 * u**2
    # The two standard projective charts cover P^1.  Both are inconsistent.
    assert inconsistent([first_jet, second_jet, u - 1], (v, u))
    assert inconsistent([first_jet, second_jet, v - 1], (v, u))
    # At first order the tangent direction [1:2x] survives.
    assert not inconsistent([first_jet, u - 1], (v, u))


if __name__ == "__main__":
    check_line_all_orders()
    check_parabola_order_two_is_projectively_empty()
    print("PASS: projective direction-contact Groebner certificates")
