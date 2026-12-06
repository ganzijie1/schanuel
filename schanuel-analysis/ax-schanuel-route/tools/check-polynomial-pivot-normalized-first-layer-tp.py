#!/usr/bin/env python3
"""Exact checks for Note 1676 (SymPy rationals only)."""

from itertools import combinations

import sympy as sp


def det(matrix):
    return sp.factor(sp.Matrix(matrix).det())


def check_case(S, T, roots, betas):
    """Check the Schur formula and every normalized square minor."""
    N = S * T
    assert len(roots) == S and all(roots[i] < roots[i + 1]
                                   for i in range(S - 1))
    pivots = list(range(N))
    base_rows = [(n, t) for n in range(S) for t in range(T)]

    def entry(row, gamma):
        n, t = row
        return sp.Rational(gamma) ** t * roots[n] ** sp.Rational(gamma)

    B = sp.Matrix([[entry(row, p) for p in pivots] for row in base_rows])
    assert B.det() > 0
    Binv = B.inv()

    M = sp.Matrix([[entry(row, beta) for beta in betas]
                   for row in base_rows])
    extra_rows = [(n, T) for n in range(S)]
    EP = sp.Matrix([[entry(row, p) for p in pivots] for row in extra_rows])
    EB = sp.Matrix([[entry(row, beta) for beta in betas]
                    for row in extra_rows])
    Schur = sp.simplify(EB - EP * Binv * M)

    X = sp.symbols("X")
    Q = sp.prod(X - x for x in roots)
    r = [sp.factor(sp.factorial(T) *
                   (roots[n] * sp.diff(Q, X).subs(X, roots[n])) ** T)
         for n in range(S)]
    D = sp.Matrix([[sp.factor(Schur[n, j] / r[n])
                    for j in range(len(betas))] for n in range(S)])

    # Independent Hermite-remainder check of the divided difference:
    # X^beta-h_beta=Q^T d_beta and D_n(beta)=d_beta(x_n).
    coefficients = Binv * M
    for j, beta in enumerate(betas):
        h_beta = sum(coefficients[p, j] * X ** p for p in pivots)
        remainder = X ** beta - h_beta
        for n in range(S):
            direct = sp.diff(remainder, X, T).subs(X, roots[n]) / (
                sp.factorial(T) * sp.diff(Q, X).subs(X, roots[n]) ** T)
            assert sp.factor(direct - D[n, j]) == 0

    P = [sp.prod(beta - p for p in pivots) for beta in betas]
    H = sp.Matrix([[sp.factor(D[n, j] / P[j])
                    for j in range(len(betas))] for n in range(S)])

    # Every ordered minor is positive.
    for k in range(1, min(S, len(betas)) + 1):
        for rows in combinations(range(S), k):
            for cols in combinations(range(len(betas)), k):
                minor = det([[H[i, j] for j in cols] for i in rows])
                assert minor > 0, (S, T, rows, cols, minor)

                # Rebuild the corresponding augmented matrix in block order.
                selected_betas = [betas[j] for j in cols]
                selected_rows = [(i, T) for i in rows]
                MR = sp.Matrix([[entry(row, beta) for beta in selected_betas]
                                for row in base_rows])
                ER = sp.Matrix([[entry(row, p) for p in pivots]
                                for row in selected_rows])
                ERR = sp.Matrix([[entry(row, beta)
                                  for beta in selected_betas]
                                 for row in selected_rows])
                augmented = B.row_join(MR).col_join(ER.row_join(ERR))

                # Sort rows into centre/jet order and columns by frequency.
                all_rows = base_rows + selected_rows
                row_order = sorted(range(N + k), key=lambda a: all_rows[a])
                all_freqs = pivots + selected_betas
                col_order = sorted(range(N + k), key=lambda a: all_freqs[a])
                sorted_aug = augmented.extract(row_order, col_order)
                assert sorted_aug.det() > 0

                lhs = minor
                denominator = (B.det()
                               * sp.prod(abs(r[i]) for i in rows)
                               * sp.prod(abs(P[j]) for j in cols))
                rhs = sp.factor(sorted_aug.det() / denominator)
                assert sp.factor(lhs - rhs) == 0

                row_sign = (-1) ** (T * sum(S - 1 - i for i in rows))
                r_sign = sp.prod(sp.sign(r[i]) for i in rows)
                assert row_sign == r_sign
                col_sign = (-1) ** sum(
                    1 for beta in selected_betas for p in pivots if p > beta)
                p_sign = sp.prod(sp.sign(P[j]) for j in cols)
                assert col_sign == p_sign

    return B.det(), H


# Perfect powers keep every rational power exact.  The frequency lists
# sample all chambers relative to the polynomial pivot block.
cases = [
    (2, 1, [sp.Integer(16), sp.Integer(256)],
     [sp.Rational(-1, 2), sp.Rational(1, 2), sp.Rational(5, 2)]),
    (3, 1, [sp.Integer(64), sp.Integer(4096), sp.Integer(262144)],
     [sp.Rational(1, 3), sp.Rational(4, 3), sp.Rational(7, 3),
      sp.Rational(10, 3)]),
    (3, 2, [sp.Integer(64), sp.Integer(4096), sp.Integer(262144)],
     [sp.Rational(-1, 3), sp.Rational(2, 3), sp.Rational(11, 3),
      sp.Rational(20, 3)]),
]

for case in cases:
    determinant, normalized = check_case(*case)
    print("case", case[0:2], "det(B)=", determinant,
          "normalized shape=", normalized.shape)

print("Note 1676 exact checks passed.")
