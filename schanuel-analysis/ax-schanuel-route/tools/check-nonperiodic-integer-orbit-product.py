#!/usr/bin/env python3
"""Finite exact interpolation checks for Note 1799.

For pairwise distinct positive bases, the confluent evaluation matrix of
q^j lambda^q is nonsingular.  This is the finite shadow of the
polynomial-exponential independence used in the closure proof.
"""

import sympy as sp


def confluent_evaluation(bases, degree):
    columns = [(lam, j) for lam in bases for j in range(degree + 1)]
    rows = []
    for q in range(len(columns)):
        rows.append([sp.Integer(q)**j * sp.Integer(lam)**q
                     for lam, j in columns])
    return sp.Matrix(rows)


if __name__ == "__main__":
    for bases in ([2, 3], [2, 3, 5], [3, 7, 11]):
        for degree in range(4):
            matrix = confluent_evaluation(bases, degree)
            assert matrix.det() != 0
    print("PASS: nonperiodic polynomial-exponential evaluation is unisolvent")

