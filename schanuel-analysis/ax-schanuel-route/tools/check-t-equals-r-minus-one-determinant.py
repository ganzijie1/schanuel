"""Exact r=4,T=3 adjacent-star coefficient determinant experiment."""

from __future__ import annotations

from itertools import combinations

import sympy as sp


ALPHA, B = sp.symbols("alpha b")


def residual_coefficients(chart, r=4, T=3):
    columns = [(i, j) for j in range(r) for i in range(r)]
    beta = [sp.Integer(i) + ALPHA*j for i, j in columns]

    def vandermonde(indices):
        return sp.prod(beta[indices[v]] - beta[indices[u]]
                       for u in range(len(indices))
                       for v in range(u + 1, len(indices)))

    positions = {column: position for position, column in enumerate(chart)}
    fixed_row_sign = sum(range(T + 2, 2*T + 2))
    coefficients = [sp.Integer(0)] * (T*(r - 1) + 1)
    for lower in combinations(chart, T):
        lower_set = set(lower)
        upper = tuple(column for column in chart if column not in lower_set)
        sign = -1 if (fixed_row_sign + sum(positions[c] + 1
                                           for c in lower)) % 2 else 1
        degree = sum(columns[column][1] for column in lower)
        b_power = sum(columns[column][0] for column in lower)
        coefficients[degree] += (
            sign * vandermonde(lower) * vandermonde(upper) * B**b_power
        )
    return tuple(map(sp.expand, coefficients))


def coefficient_minor(T):
    r = T + 1
    low = tuple(range(T))
    high = tuple(range(T*r, (T + 1)*r))
    base = low + high
    incoming_columns = [column for column in range(r*r)
                        if column not in base]
    assert len(incoming_columns) == T*T
    charts = [base] + [tuple(sorted((set(base) - {0}) | {incoming}))
                       for incoming in incoming_columns]
    columns = [residual_coefficients(chart, r=r, T=T) for chart in charts]
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))


if __name__ == "__main__":
    expected = {
        1: -ALPHA * (B - 1)**2,
        2: (-2**5 * ALPHA**5 * B**5 * (2*ALPHA - 1)**2
            * (2*ALPHA + 1)**2 * (B - 1)**10),
        3: (2**15 * 3**13 * ALPHA**15 * B**27 * (B - 1)**36
            * (3*ALPHA - 1)**9 * (3*ALPHA + 1)**9
            * (3*ALPHA - 2)**3 * (3*ALPHA + 2)**3),
    }
    for T in range(1, 4):
        matrix = coefficient_minor(T)
        print("matrix built", T, matrix.shape, flush=True)
        determinant = sp.factor(matrix.det(method="domain-ge"))
        assert sp.expand(determinant - expected[T]) == 0
        print(T, sp.factor_list(determinant), flush=True)

    determinant = expected[3]
    assert sp.Poly(determinant, ALPHA).degree() == 39
    assert sp.Poly(determinant, B).degree() == 63
    matrix = coefficient_minor(3)
    rank_data = {
        "alpha=0": matrix.subs(ALPHA, 0).rank(),
        "alpha=1/3": matrix.subs({ALPHA: sp.Rational(1, 3), B: 2}).rank(),
        "alpha=2/3": matrix.subs({ALPHA: sp.Rational(2, 3), B: 2}).rank(),
        "b=0": matrix.subs({ALPHA: sp.Rational(2, 7), B: 0}).rank(),
        "b=1": matrix.subs({ALPHA: sp.Rational(2, 7), B: 1}).rank(),
    }
    assert rank_data == {"alpha=0": 3, "alpha=1/3": 4,
                         "alpha=2/3": 7, "b=0": 0, "b=1": 3}
    print("rank data", rank_data)
    print("PASS: exact T=r-1 determinants checked through T=3")
