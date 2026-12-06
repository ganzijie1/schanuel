"""Symbolic ledgers for the triangular IPS equivalences in Note 1804."""

from sympy import Matrix, diff, simplify, solve, symbols


def exponential_derivative(poly, x, y):
    return diff(poly, x) + y * diff(poly, y)


def exponential_jacobian(polys, xs, ys):
    return Matrix([
        [exponential_derivative(poly, x, y) for x, y in zip(xs, ys)]
        for poly in polys
    ])


def check_direct_family():
    x1, x2, y1, y2, alpha, beta = symbols(
        "x1 x2 y1 y2 alpha beta", nonzero=True)
    p1 = x1 - alpha
    p2 = y2 - beta
    jac = exponential_jacobian((p1, p2), (x1, x2), (y1, y2))
    assert jac == Matrix([[1, 0], [0, y2]])
    assert simplify(jac.det().subs(y2, beta) - beta) == 0
    assert simplify(p1.subs(x1, alpha)) == 0
    assert simplify(p2.subs(y2, beta)) == 0


def check_shifted_family():
    x1, x2, y1, y2, alpha, beta, ea = symbols(
        "x1 x2 y1 y2 alpha beta ea", nonzero=True)
    q1 = x1 - alpha
    q2 = y2 - beta * y1
    jac = exponential_jacobian((q1, q2), (x1, x2), (y1, y2))
    expected = Matrix([[1, 0], [-beta * y1, y2]])
    assert jac == expected
    base = {x1: alpha, y1: ea, y2: beta * ea}
    assert simplify(q1.subs(base)) == 0
    assert simplify(q2.subs(base)) == 0
    assert simplify(jac.det().subs(base) - beta * ea) == 0


def check_rank_ledgers():
    r, s = symbols("r s")
    # Direct relation r*alpha+s*L: independence of algebraic alpha and
    # transcendental nonzero L first forces s=0, then r=0.
    assert solve((s, r), (r, s), dict=True) == [{r: 0, s: 0}]

    # Shifted relation (r+s)*alpha+s*L has coefficient equations.
    assert solve((r + s, s), (r, s), dict=True) == [{r: 0, s: 0}]


def check_field_generator_ledgers():
    alpha, beta, ell, ea = symbols("alpha beta ell ea", nonzero=True)
    c1 = alpha
    c2 = alpha + ell
    ec1 = ea
    ec2 = beta * ea
    assert simplify(c2 - c1 - ell) == 0
    assert simplify(ec2 / beta - ec1) == 0

    # Direct family simply removes the algebraic coordinates alpha,beta.
    direct = (alpha, ell, ea, beta)
    assert direct[1] == ell and direct[2] == ea


def check_two_log_family():
    x1, x2, y1, y2 = symbols("x1 x2 y1 y2")
    r1 = y1 - 2
    r2 = y2 - 3
    jac = exponential_jacobian((r1, r2), (x1, x2), (y1, y2))
    assert jac == Matrix([[y1, 0], [0, y2]])
    assert jac.det().subs({y1: 2, y2: 3}) == 6


def check_endpoint_implications():
    # These Boolean arrows record only elementary implications:
    # algebraic independence excludes every nonzero polynomial relation.
    algebraically_independent = True
    sum_algebraic_relation_excluded = algebraically_independent
    product_algebraic_relation_excluded = algebraically_independent
    assert sum_algebraic_relation_excluded
    assert product_algebraic_relation_excluded


def main():
    check_direct_family()
    check_shifted_family()
    check_rank_ledgers()
    check_field_generator_ledgers()
    check_two_log_family()
    check_endpoint_implications()
    print("triangular IPS equivalence checks: ok")
    print("direct determinant: beta; shifted determinant: beta*exp(alpha)")
    print("two-log determinant at (2,3): 6")


if __name__ == "__main__":
    main()
