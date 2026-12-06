"""Symbolic checks for the explicit Ax-equality branch in Note 1802."""

from sympy import Matrix, diff, exp, log, simplify, solve, symbols


def exponential_derivative(poly, x, y):
    return diff(poly, x) + y * diff(poly, y)


def check_system_and_jacobian():
    x1, x2, y1, y2 = symbols("x1 x2 y1 y2")
    p1 = x1 - 2
    p2 = y2 - x1 * y1
    jacobian = Matrix([
        [exponential_derivative(p1, x1, y1),
         exponential_derivative(p1, x2, y2)],
        [exponential_derivative(p2, x1, y1),
         exponential_derivative(p2, x2, y2)],
    ])
    expected = Matrix([[1, 0], [-(1 + x1) * y1, y2]])
    assert all(simplify(entry) == 0 for entry in jacobian - expected)
    assert simplify(jacobian.det() - y2) == 0

    base = {x1: 2, y1: exp(2), y2: 2 * exp(2)}
    assert simplify(p1.subs(base)) == 0
    assert simplify(p2.subs(base)) == 0
    assert simplify(jacobian.det().subs(base) - 2 * exp(2)) == 0


def check_branch():
    t = symbols("t")
    z1 = 2 + t
    z2 = z1 + log(z1)
    y1 = exp(z1)
    # Use e^(z1+Log z1)=z1 e^z1 on the chosen local branch.
    y2 = z1 * y1
    assert simplify((z1 - 2) - t) == 0
    assert simplify(y2 - z1 * y1) == 0
    assert simplify((z2 - z1) - log(2 + t)) == 0
    assert simplify(exp(-2) * y1 - exp(t)) == 0

    # No affine-line relation: z1''=0 while z2''=-1/z1^2.
    assert simplify(diff(z1, t, 2)) == 0
    assert simplify(diff(z2, t, 2) + 1 / z1**2) == 0


def check_character_and_mod_constants_rank():
    s, a, b = symbols("s a b")
    # d/dt(a z1+b z2)=(a+b)+b/s.  Identical vanishing means
    # the polynomial (a+b)s+b is zero coefficientwise.
    numerator = (a + b) * s + b
    poly_coefficients = [numerator.coeff(s, 1), numerator.coeff(s, 0)]
    assert solve(poly_coefficients, (a, b), dict=True) == [{a: 0, b: 0}]

    # The same numerator is the logarithmic derivative of
    # Y1^a Y2^b=s^b exp((a+b)s).
    log_character_derivative = (a + b) + b / s
    assert simplify(s * log_character_derivative - numerator) == 0


def check_generator_ledger():
    # Formal names suffice for the two inclusions
    # C(t,z1,z2,e^z1,e^z2)=C(t,Log(2+t),e^t).
    t, ell, et, e2 = symbols("t ell et e2", nonzero=True)
    z1 = 2 + t
    z2 = z1 + ell
    ez1 = e2 * et
    ez2 = z1 * ez1
    assert simplify(z2 - z1 - ell) == 0
    assert simplify(ez1 / e2 - et) == 0
    assert simplify(ez2 - z1 * ez1) == 0


def main():
    check_system_and_jacobian()
    check_branch()
    check_character_and_mod_constants_rank()
    check_generator_ledger()
    print("Ax-equality nonradial simple-branch checks: ok")
    print("exponential Jacobian determinant: Y2 (base value 2*exp(2))")
    print("constant-character coefficient kernel: zero")


if __name__ == "__main__":
    main()
