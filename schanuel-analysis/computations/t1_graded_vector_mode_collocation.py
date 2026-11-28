"""Exact discovery checks for the graded two-window vector-mode matrix.

Rows are (color j, Taylor order ell), columns are (mode m, polynomial
order a).  After factorial row/column scaling the entry is
    2**(j*m) * binomial(ell, a) * m**(ell-a), ell >= a.
This has the same rank as [z^ell] v_m exp(mz) z^a.
"""

from math import comb

import sympy as sp


def matrix(c: int, order: int, q: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                (sp.Integer(2) ** (j * m))
                * (comb(ell, a) * sp.Integer(m) ** (ell - a) if ell >= a else 0)
                for m in range(2 * c)
                for a in range(q + 1)
            ]
            for j in range(c)
            for ell in range(order)
        ]
    )


def symbolic_matrix(c: int, A: int, Q: sp.Symbol) -> sp.Matrix:
    q = A // 2
    return sp.Matrix(
        [
            [
                Q ** (j * m)
                * (comb(ell, a) * sp.Integer(m) ** (ell - a) if ell >= a else 0)
                for j in range(c)
                for ell in range(A + 1)
            ]
            for m in range(2 * c)
            for a in range(q + 1)
        ]
    )


def predicted_lowest_exponent(c: int, q: int) -> int:
    return (q + 1) * sum(
        j * (4 * (c - 1 - j) + 1) for j in range(c)
    )


def symbolic_odd_audit(c: int, q: int) -> dict[str, object]:
    """Check the primitive lowest-Q term used by the uniform proof."""
    Q = sp.symbols("Q")
    A = 2 * q + 1
    determinant = sp.Poly(
        symbolic_matrix(c, A, Q).det(method="domain-ge"), Q, domain=sp.ZZ
    )
    lowest = min(monomial[0] for monomial, _ in determinant.terms())
    coefficient = determinant.coeff_monomial(Q**lowest)
    assert lowest == predicted_lowest_exponent(c, q)
    assert abs(coefficient) == 1
    result = {
        "c": c,
        "A": A,
        "lowest_Q_exponent": lowest,
        "primitive_lowest_coefficient": coefficient,
    }
    print(result, flush=True)
    return result


def audit(c: int, A: int) -> dict[str, object]:
    q = A // 2
    M = matrix(c, A + 1, q)
    rank = M.rank()
    result = {
        "c": c,
        "A": A,
        "q": q,
        "shape": M.shape,
        "rank": rank,
        "full_row_rank": rank == M.rows,
    }
    if M.rows == M.cols:
        result["determinant"] = sp.factor(M.det(method="domain-ge"))
    print(result, flush=True)
    return result


if __name__ == "__main__":
    for c in range(1, 5):
        for A in range(1, 6):
            audit(c, A)
    for c, q in ((1, 0), (2, 0), (2, 1), (2, 2), (3, 0), (3, 1)):
        symbolic_odd_audit(c, q)
