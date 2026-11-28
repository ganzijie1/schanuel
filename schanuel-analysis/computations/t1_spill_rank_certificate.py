"""Small exact regression for the positive-spill determinant certificate.

This builds only the canonical q(q+1) Newton-difference minor from
T1-FILTERED-SPILL-ENDPOINT-COMPLEX.md (72), never the ambient selector.
The default range stops at q=4.
"""

from math import comb, factorial

import sympy as sp

from t1_explicit_edge_matrix import differences_at_zero


def canonical_spill_minor(q: int) -> sp.Matrix:
    A = 2 * q
    x = sp.symbols("x")
    columns = []
    for d in range(2 * q):
        n = min(q, A - d)
        dimension = min(d, 2 * q - d - 1) + 1
        zero_factor = sp.prod(x - r for r in range(n + 1, A - d + 1))
        for h in range(dimension):
            polynomial = sp.Poly(
                zero_factor * sp.prod(x - r for r in range(h)), x
            )
            values = [polynomial.eval(i) for i in range(n + 1)]
            columns.append(
                (d, [-value for value in values], differences_at_zero(values))
            )

    rows = [
        (delta, mode, a)
        for delta in range(1, q + 1)
        for mode in range(2)
        for a in range(q - delta + 1)
    ]
    matrix = sp.zeros(len(rows), len(columns))
    for column, (d, p_values, q_values) in enumerate(columns):
        for row, (delta, mode, a) in enumerate(rows):
            b = a + delta
            if b >= len(p_values):
                continue
            coefficient = p_values[b] if mode == 0 else q_values[b]
            matrix[row, column] = (
                (-1) ** (d + delta)
                * sp.Rational(comb(d + b, b - delta), factorial(b))
                * coefficient
            )
    return matrix


def predicted_determinant(q: int) -> sp.Rational:
    denominator = sp.prod(
        sp.Integer(k) ** (k * (q - k + 1)) for k in range(2, q + 1)
    )
    return sp.Rational((-1) ** (q * (q + 1) // 2), denominator)


def cleared_factor(q: int) -> int:
    return int(sp.prod(sp.factorial(k) ** q for k in range(2, q + 1)))


if __name__ == "__main__":
    for q in range(1, 5):
        matrix = canonical_spill_minor(q)
        determinant = sp.factor(matrix.det())
        expected = predicted_determinant(q)
        assert determinant == expected
        print(
            {
                "q": q,
                "shape": matrix.shape,
                "determinant": determinant,
                "factorial_cleared_factor": cleared_factor(q),
            },
            flush=True,
        )
