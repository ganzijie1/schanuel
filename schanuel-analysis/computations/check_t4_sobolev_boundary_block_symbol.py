from math import comb, factorial

import sympy as sp


def harmonic(k: int, q: int) -> sp.Rational:
    return sum((sp.Rational(1, a**q) for a in range(1, k + 1)), sp.Rational(0))


def boundary_coefficients(n: int, m: int, j: int):
    t = sp.symbols("t")
    symbol = sp.Integer(1)
    for a in range(1, j + 1):
        symbol *= (1 + t / sp.Integer(a)) ** (-m)
    for b in range(1, n - j + 1):
        symbol *= (1 - t / sp.Integer(b)) ** (-m)
    return [sp.simplify(sp.diff(symbol, t, r).subs(t, 0) / factorial(r)) for r in range(m)]


def toeplitz_lower(coefficients):
    m = len(coefficients)
    return sp.Matrix(m, m, lambda r, q: coefficients[r - q] if q <= r else 0)


def check_harmonic_recurrence() -> None:
    for n, m in ((2, 2), (3, 3), (5, 4)):
        for j in range(n + 1):
            h = boundary_coefficients(n, m, j)
            for r in range(1, m):
                rhs = m * sum(
                    ((-1) ** q * harmonic(j, q) + harmonic(n - j, q))
                    * h[r - q]
                    for q in range(1, r + 1)
                )
                assert sp.simplify(r * h[r] - rhs) == 0


def check_adjacent_transport() -> None:
    t = sp.symbols("t")
    for n, m in ((2, 2), (3, 3), (5, 4)):
        for j in range(n):
            left_h = sum(boundary_coefficients(n, m, j + 1)[r] * t**r for r in range(m))
            right_h = sum(boundary_coefficients(n, m, j)[r] * t**r for r in range(m))
            difference = (
                (n - j) ** m * (j + 1 + t) ** m * left_h
                - (j + 1) ** m * (n - j - t) ** m * right_h
            )
            for r in range(m):
                assert sp.expand(difference).coeff(t, r) == 0


def direct_local_map(n: int, m: int, j: int, degree: int):
    x, t = sp.symbols("x t")
    result = sp.zeros(m, degree)
    for s in range(degree):
        regular = (j + t) ** s
        for ell in range(n + 1):
            if ell != j:
                regular *= (j + t - ell) ** (-m)
        for r in range(m):
            i = m - 1 - r
            coefficient = sp.diff(regular, t, r).subs(t, 0) / factorial(r)
            result[r, s] = sp.simplify(coefficient / factorial(i))
    return result


def formula_local_map(n: int, m: int, j: int, degree: int):
    h = boundary_coefficients(n, m, j)
    boundary = toeplitz_lower(h)
    derivative = sp.Matrix(
        m,
        degree,
        lambda q, s: comb(s, q) * j ** (s - q) if q <= s else 0,
    )
    factorial_metric = sp.diag(*[sp.Rational(1, factorial(m - 1 - r)) for r in range(m)])
    leading = sp.Rational(
        (-1) ** (m * (n - j)),
        factorial(j) ** m * factorial(n - j) ** m,
    )
    return leading * factorial_metric * boundary * derivative


def check_same_metric_projector() -> None:
    for n, m, order in ((2, 2, 3), (2, 3, 4), (3, 2, 4)):
        degree = m * (n + 1) - order
        blocks = []
        for j in range(n + 1):
            direct = direct_local_map(n, m, j, degree)
            formula = formula_local_map(n, m, j, degree)
            assert direct == formula
            blocks.append(formula)
        matrix = sp.Matrix.vstack(*blocks)
        assert matrix.rank() == degree
        gram = matrix.T * matrix
        projection = matrix * gram.inv() * matrix.T
        assert projection.T == projection
        assert projection * projection == projection


def multiplication_matrix(coefficients, m: int):
    return sp.Matrix(
        m,
        m,
        lambda r, q: coefficients[r - q] if q <= r and r - q < len(coefficients) else 0,
    )


def check_minimal_polynomial_length() -> None:
    t = sp.symbols("t")
    for n, m in ((2, 2), (3, 3), (5, 5), (6, 6)):
        for j in (0, n // 2, n - 1):
                rho_power = ((1 - t / sp.Integer(n - j)) / (1 + t / sp.Integer(j + 1))) ** m
                coefficients = [
                    sp.simplify(sp.diff(rho_power, t, r).subs(t, 0) / factorial(r))
                    for r in range(m)
                ]
                transfer = multiplication_matrix(coefficients, m)
                nilpotent = transfer - sp.eye(m)
                assert nilpotent**m == sp.zeros(m)
                assert nilpotent ** (m - 1) != sp.zeros(m)


def check_integral_obstruction() -> None:
    h = boundary_coefficients(2, 3, 0)
    assert h[1] == sp.Rational(9, 2)
    boundary = toeplitz_lower(h)
    assert boundary.det() == 1
    assert any(value.q != 1 for value in boundary)


def main() -> None:
    check_harmonic_recurrence()
    check_adjacent_transport()
    check_same_metric_projector()
    check_minimal_polynomial_length()
    check_integral_obstruction()
    print("T4 Sobolev boundary block-symbol audit: PASS")


if __name__ == "__main__":
    main()
