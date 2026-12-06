#!/usr/bin/env python3
"""Exact audits for Note 1072: TP obstruction and Gram quotient identity."""

from itertools import combinations

import sympy as sp


def honest_polynomial_matrix(n: int):
    x = sp.symbols("x")
    columns = [(a, r) for a in range(n+1) for r in range(a+1)
               if a+r <= n]
    matrix = sp.Matrix([
        [sp.expand(x**(a+r)*(x+2)**r*(x+1)**(n-a)).coeff(x, k)
         for a, r in columns]
        for k in range(2*n)
    ])
    return columns, matrix


def tp_sign_obstruction():
    columns, matrix = honest_polynomial_matrix(3)
    labels = [
        ((0, 2), ((0, 0), (1, 0)), 2),
        ((0, 2), ((0, 0), (1, 1)), 2),
        ((0, 2), ((0, 0), (2, 0)), 1),
        ((0, 3), ((0, 0), (1, 0)), 1),
        ((2, 3), ((1, 1), (2, 0)), -3),
    ]
    product = 1
    for rows, kinds, expected in labels:
        cols = tuple(columns.index(kind) for kind in kinds)
        value = int(matrix.extract(rows, cols).det())
        assert value == expected
        product *= value
    # In this product every row sign and every column sign occurs an even
    # number of times.  Its negative sign is therefore invariant under all
    # independent row/column sign changes.
    assert product == -12
    return labels, product


def gram_identity():
    # A nonsingular exact example with r=2 old rows and m=2 new rows.
    P = sp.Matrix([[1, 2, 0, 1], [0, 1, 1, 3]])
    C = sp.Matrix([[2, 0, 1, 1], [1, -1, 2, 0]])
    projection = sp.eye(P.cols)-P.T*(P*P.T).inv()*P
    gamma = sp.simplify(C*projection*C.T)
    stacked = P.col_join(C)
    ratio = sp.factor((stacked*stacked.T).det()/(P*P.T).det())
    assert sp.factor(gamma.det()-ratio) == 0
    cb = sum(stacked[:, cols].det()**2
             for cols in combinations(range(stacked.cols), stacked.rows))
    assert sp.factor(cb-(stacked*stacked.T).det()) == 0
    assert gamma.det() > 0
    return gamma, sp.factor(gamma.det()), ratio


if __name__ == "__main__":
    labels, product = tp_sign_obstruction()
    gamma, determinant, ratio = gram_identity()
    print({"tp_obstruction_minors": labels,
           "sign_invariant_product": product})
    print({"gram": gamma, "gram_determinant": determinant,
           "cauchy_binet_ratio": ratio})
    print("PASS: naive total positivity is impossible, while the quotient "
          "Gram determinant is an exact sum-of-squares certificate")
