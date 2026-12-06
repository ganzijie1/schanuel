#!/usr/bin/env python3
"""Exact audits for Note 1743; no economic-window rank theorem."""

from __future__ import annotations

import sympy as s


def hermite_coefficient_basis(T):
    size = 2 * T + 1
    rows = []
    for degree in range(T + 1):
        row = [s.Integer(0)] * size
        row[degree] = 1
        rows.append(row)
    for degree in range(T):
        row = [s.Integer(0)] * size
        row[T + 1 + degree] = 1
        rows.append(row)
    return s.Matrix(rows)


def evaluate_rows(rows, point, T):
    x, y = point
    values = s.Matrix([x**degree for degree in range(T + 1)]
                      + [y * x**degree for degree in range(T)])
    return rows * values


def canonical_q(pivots, m):
    rows = []
    for lead_a, lead_c in ((1, 0), (0, 1)):
        unknown = s.symbols(f"a0:{m}") + s.symbols(f"c0:{m}")
        aa = list(unknown[:m]) + [s.Integer(lead_a)]
        cc = list(unknown[m:]) + [s.Integer(lead_c)]
        equations = [
            sum(aa[d] * x**d for d in range(m + 1))
            + y * sum(cc[d] * x**d for d in range(m + 1))
            for x, y in pivots
        ]
        solution = s.solve(equations, unknown, dict=True)
        assert len(solution) == 1
        rows.append((
            [s.factor(value.subs(solution[0])) for value in aa],
            [s.factor(value.subs(solution[0])) for value in cc],
        ))
    return rows


def pair_coefficients(a, c, T):
    row = [s.Integer(0)] * (2 * T + 1)
    for degree, value in enumerate(a):
        if value != 0:
            assert degree <= T
            row[degree] = value
    for degree, value in enumerate(c):
        if value != 0:
            assert degree < T
            row[T + 1 + degree] = value
    return row


def check_schur_module_identity():
    m, T = 2, 4
    theta = s.Integer(2)
    alpha, b = s.Rational(2, 7), s.Integer(3)
    labels = [(0, 2), (1, 2), (2, 2), (1, 0)]
    pivots = [(s.Rational(i) + alpha * j, b**i * theta**j)
              for i, j in labels]

    basis = hermite_coefficient_basis(T)
    old_indices = list(range(m)) + list(range(T + 1, T + 1 + m))
    new_indices = [i for i in range(2 * T + 1) if i not in old_indices]
    old = basis.extract(old_indices, range(2 * T + 1))
    new = basis.extract(new_indices, range(2 * T + 1))
    pivot_old = s.Matrix.hstack(
        *(evaluate_rows(old, point, T) for point in pivots))
    pivot_new = s.Matrix.hstack(
        *(evaluate_rows(new, point, T) for point in pivots))
    assert pivot_old.det() != 0
    schur_rows = s.simplify(new - pivot_new * pivot_old.inv() * old)
    assert schur_rows.rank() == 2 * (T - m) + 1

    qrows = canonical_q(pivots, m)
    candidates = []
    for which, upper in ((0, T - m), (1, T - m - 1)):
        aa, cc = qrows[which]
        for shift in range(upper + 1):
            candidates.append(pair_coefficients(
                [s.Integer(0)] * shift + aa,
                [s.Integer(0)] * shift + cc, T))
    candidate_rows = s.Matrix(candidates)
    assert candidate_rows.rank() == 2 * (T - m) + 1
    assert schur_rows.rref()[0] == candidate_rows.rref()[0]
    for point in pivots:
        assert evaluate_rows(candidate_rows, point, T) == s.zeros(
            2 * (T - m) + 1, 1)


def check_two_pivot_nonclosure():
    x, b = s.symbols("x b")
    q00, q01 = x + 1 / (b - 1), -1 / (b - 1)
    q10, q11 = b / (b - 1), x - b / (b - 1)
    assert s.factor(q00.subs(x, 0) + q01) == 0
    assert s.factor(q10.subs(x, 0) + q11.subs(x, 0)) == 0
    assert s.factor(q00.subs(x, 1) + b * q01) == 0
    assert s.factor(q10.subs(x, 1) + b * q11.subs(x, 1)) == 0

    def transformed(i):
        y = b**i
        rho0 = q00.subs(x, i) + q01 * y
        rho1 = q10 + q11.subs(x, i) * y
        return s.factor(rho1 / rho0)

    assert transformed(2) == -b
    assert transformed(3) == -b * (2 * b + 1) / (b + 2)
    assert transformed(4) == -b * (3 * b**2 + 2 * b + 1) / (
        b**2 + 2 * b + 3)
    defect = s.factor(transformed(2) * transformed(4) - transformed(3)**2)
    expected = -b**2 * (b - 1)**3 * (b + 1) / (
        (b + 2)**2 * (b**2 + 2 * b + 3))
    assert s.factor(defect - expected) == 0


def check_finite_difference_spill():
    z, b = s.symbols("z b")
    for m in range(1, 8):
        A = s.sympify(s.prod(z + k for k in range(1, m)))
        value = sum(
            (-1)**(m + i) * s.binomial(m, i) * b**(m - i)
            * b**i * ((z + i) * A.subs(z, z + i))
            for i in range(m + 1)
        )
        assert s.expand(value) == b**m * s.factorial(m)


def check_clean_grid_nonclosure():
    theta = s.symbols("Theta")
    alpha, b, m = s.Rational(2, 7), s.Integer(3), 2
    labels = [(0, 2), (1, 2), (2, 2), (1, 0)]
    pivots = [(s.Rational(i) + alpha * j, b**i * theta**j)
              for i, j in labels]
    B = s.Matrix([[x**d for x, y in pivots] for d in range(m)]
                 + [[y * x**d for x, y in pivots] for d in range(m)])
    assert s.factor(B.det()) == 24 * theta**2 * (5 * theta**2 - 9) / 7

    qrows = canonical_q(pivots, m)

    def rho(i, j, row):
        x, y = s.Rational(i) + alpha * j, b**i * theta**j
        aa, cc = row
        return s.factor(sum(aa[d] * x**d for d in range(m + 1))
                        + y * sum(cc[d] * x**d for d in range(m + 1)))

    transformed = [s.factor(rho(i, 1, qrows[1]) / rho(i, 1, qrows[0]))
                   for i in range(3)]
    defect = s.factor(transformed[0] * transformed[2] - transformed[1]**2)
    numerator = s.factor(s.together(defect).as_numer_denom()[0])
    assert numerator != 0
    assert s.rem(numerator, theta**4 * (5 * theta**2 - 9)**2, theta) == 0


if __name__ == "__main__":
    check_schur_module_identity()
    check_two_pivot_nonclosure()
    check_finite_difference_spill()
    check_clean_grid_nonclosure()
    print("PASS: matrix-Christoffel Schur heredity and orbit nonclosure checked")
    print("SCOPE: exact quotient identity plus counterexamples; no economic rank theorem")
