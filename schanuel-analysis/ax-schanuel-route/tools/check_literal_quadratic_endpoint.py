import sympy as sp

s, z, u, y = sp.symbols("s z u y", nonzero=True)
n, rho = sp.symbols("n rho", integer=True, nonnegative=True)

X = u * s**2
Y = y
A = Y - X
C = X + Y


def E(f):
    return sp.expand(s * sp.diff(f, s) - z * sp.diff(f, z) + z * A * f)


def D(f):
    return sp.expand((1 + s * z) / s * (sp.diff(f, z) - C * f))


def zcoeff(expr, power):
    return sp.expand(expr).coeff(z, power)


def evaluate_right_operator(expr, f_s, n_value):
    # In the displayed Q1 formula, S and N act on the input to their right.
    S_on_f = s * sp.diff(f_s, s)
    return sp.expand(expr[0] * S_on_f + expr[1] * n_value * f_s + expr[2] * f_s)


def check_monomial(n_value, rho_value):
    f_s = s**rho_value
    f = f_s * z**n_value

    q1_e2 = evaluate_right_operator(
        (2*A, -2*A, -A - 2*X), f_s, n_value)
    q1_ed = evaluate_right_operator(
        (-C, 2*Y, A - s**-1*A*C), f_s, n_value)
    q1_d2 = evaluate_right_operator(
        (0, -2*C, -C + 2*s**-1*C**2), f_s, n_value)

    assert sp.simplify(zcoeff(E(E(f)), n_value + 2) - A**2*f_s) == 0
    assert sp.simplify(zcoeff(E(E(f)), n_value + 1) - q1_e2) == 0

    assert sp.simplify(zcoeff(E(D(f)), n_value + 2) + A*C*f_s) == 0
    assert sp.simplify(zcoeff(E(D(f)), n_value + 1) - q1_ed) == 0
    assert sp.simplify(zcoeff(D(E(f)), n_value + 1) - q1_ed) == 0

    assert sp.simplify(zcoeff(D(D(f)), n_value + 2) - C**2*f_s) == 0
    assert sp.simplify(zcoeff(D(D(f)), n_value + 1) - q1_d2) == 0


if __name__ == "__main__":
    for n_value in range(1, 9):
        for rho_value in range(0, 7):
            check_monomial(n_value, rho_value)
    print("PASS: literal quadratic endpoint shift-one and shift-two formulas")

