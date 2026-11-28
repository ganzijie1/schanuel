"""Exact checks for the A=1 Toeplitz border-resultant theorem.

The all-B theorem is proved in A1-TOEPLITZ-BORDER-RESULTANT-RECURRENCE.md.
Bounded product checks here are regression evidence only.
"""

from __future__ import annotations

import argparse

import sympy as sp


Z = sp.symbols("z")


def toeplitz_matrix(B: int, q: sp.Expr) -> sp.Matrix:
    return sp.Matrix(
        B + 1,
        B + 1,
        lambda i, j: 0
        if i == j
        else sp.cancel(sp.Integer(i - j) / (q ** (i - j) - 1)),
    )


def candidate(B: int, q: sp.Expr) -> sp.Expr:
    value = sp.Integer((-1) ** (B * (B + 1) // 2))
    value *= (q - 1) ** (B * (B**2 - 1) // 3)
    for k in range(2, B + 1):
        q_integer = (q**k - 1) / (q - 1)
        exponent = 2 * (B - k + 1) * (B - 2 * k + 1)
        value *= q_integer**exponent
    return sp.cancel(value)


def control_determinant(matrix: sp.Matrix) -> sp.Expr:
    one = sp.ones(matrix.rows, 1)
    columns = [one]
    for _ in range(1, matrix.rows):
        columns.append(matrix * columns[-1])
    return sp.cancel(sp.Matrix.hstack(*columns).det(method="domain-ge"))


def border_data(B: int, q: sp.Expr):
    full = toeplitz_matrix(B, q)
    old = full[:-1, :-1]
    u = full[:-1, -1]
    v = full[-1:, :-1]
    one = sp.ones(B, 1)
    resolvent_numerator = Z * sp.eye(B) - old
    p = sp.Poly(resolvent_numerator.det(), Z)
    adjugate = resolvent_numerator.adjugate()
    alpha = sp.Poly((v * adjugate * u)[0], Z)
    beta = sp.Poly((v * adjugate * one)[0], Z)
    p_full = sp.Poly(Z * p.as_expr() - alpha.as_expr(), Z)
    return full, old, p, beta, p_full, adjugate


def exact_border_check(B: int, q: sp.Expr) -> tuple[sp.Expr, sp.Expr]:
    full, old, p, beta, p_full, adjugate = border_data(B, q)
    one_old = sp.ones(B, 1)
    q_old = sp.diag(*(q**i for i in range(B)))
    s_old = sp.Poly((one_old.T * q_old * adjugate * one_old)[0], Z)

    numerator = sp.Poly(
        s_old.as_expr() * p_full.as_expr()
        + q**B * (p.as_expr() + beta.as_expr()) ** 2,
        Z,
    )
    s_recurrence, remainder = sp.div(numerator, p)
    assert remainder.is_zero

    one = sp.ones(B + 1, 1)
    q_full = sp.diag(*(q**i for i in range(B + 1)))
    s_full = sp.Poly(
        (one.T * q_full * (Z * sp.eye(B + 1) - full).adjugate() * one)[0],
        Z,
    )
    assert sp.cancel(s_full.as_expr() - s_recurrence.as_expr()) == 0

    resultant = sp.resultant(p_full.as_expr(), s_full.as_expr(), Z)
    denominator_resultant = sp.resultant(p_full.as_expr(), p.as_expr(), Z)
    boundary_resultant = sp.resultant(
        p_full.as_expr(), p.as_expr() + beta.as_expr(), Z
    )
    collapsed = sp.cancel(
        q ** (B * (B + 1))
        * boundary_resultant**2
        / denominator_resultant
    )
    assert sp.cancel(resultant - collapsed) == 0

    delta = control_determinant(full)
    triangular = B * (B + 1) // 2
    border_formula = sp.cancel(
        (-1) ** triangular
        * q**triangular
        * boundary_resultant**2
        / denominator_resultant
    )
    assert sp.cancel(delta**2 - border_formula) == 0
    return delta, border_formula


def first_factorizations() -> None:
    q = sp.symbols("q")
    expected = {
        1: (-q / (q - 1) ** 2, -1 / (q - 1)),
        2: (
            -q**3 / ((q - 1) ** 2 * (q + 1) ** 4),
            -(q - 1) / (q + 1) ** 4,
        ),
        3: (
            q**6 * (q - 1) ** 4 / ((q + 1) ** 4 * (q**2 + q + 1) ** 6),
            (q - 1) ** 10 / ((q + 1) ** 2 * (q**2 + q + 1) ** 7),
        ),
    }
    for B, (expected_denominator, expected_boundary) in expected.items():
        _, _, p, beta, p_full, _ = border_data(B, q)
        denominator = sp.resultant(p_full.as_expr(), p.as_expr(), Z)
        boundary = sp.resultant(p_full.as_expr(), p.as_expr() + beta.as_expr(), Z)
        assert sp.cancel(denominator - expected_denominator) == 0
        assert sp.cancel(boundary - expected_boundary) == 0


def finite_checks(max_B: int, q_values: list[int]) -> list[tuple[int, int]]:
    records = []
    for q_value in q_values:
        q = sp.Rational(q_value)
        for B in range(1, max_B + 1):
            delta, _ = exact_border_check(B, q)
            assert sp.cancel(delta - candidate(B, q)) == 0
            records.append((B, q_value))
    return records


def symbolic_small_checks() -> None:
    q = sp.symbols("q")
    for B in range(1, 3):
        delta, _ = exact_border_check(B, q)
        assert sp.cancel(delta - candidate(B, q)) == 0


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=4)
    parser.add_argument("--q-values", nargs="*", type=int, default=[2, 3])
    args = parser.parse_args()

    first_factorizations()
    symbolic_small_checks()
    records = finite_checks(args.max_B, args.q_values)
    print(
        {
            "all_B_border_resultant_formula": "THEOREM_IN_REPORT",
            "finite_product_checks": records,
            "all_B_resultant_product_recurrence": "OPEN",
            "A1_TOEPLITZ_BORDER_RESULTANT": "PASS",
        }
    )


if __name__ == "__main__":
    main()
