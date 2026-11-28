"""Exact rank/Smith audit for simultaneous D- and J-origin constraints."""

from math import factorial

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def falling(k, i):
    return 0 if i > k else factorial(k) // factorial(k - i)


def constraint_matrix(max_z_degree, max_w_degree, d_jets, j_jets):
    columns = [
        (i, j)
        for j in range(max_w_degree + 1)
        for i in range(max_z_degree + 1)
    ]
    rows = []
    for b in range(j_jets):
        for k in range(d_jets):
            row = []
            for i, j in columns:
                if i > k:
                    row.append(0)
                    continue
                exponent = k - i + b
                row.append(falling(k, i) * j**exponent)
            rows.append(row)
    return sp.Matrix(rows)


def diagnostic(max_z_degree, max_w_degree, d_jets, j_jets):
    matrix = constraint_matrix(
        max_z_degree, max_w_degree, d_jets, j_jets
    )
    rank = matrix.rank()
    normal = smith_normal_form(matrix, domain=ZZ)
    factors = [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]
    print(
        f"A={max_z_degree} B={max_w_degree} K={d_jets} H={j_jets-1} "
        f"shape={matrix.shape} rank={rank} nullity={matrix.cols-rank}"
    )
    print(f"  smith={factors}")


def main():
    for case in (
        (3, 2, 3, 1),
        (3, 2, 3, 2),
        (3, 2, 3, 3),
        (4, 3, 4, 1),
        (4, 3, 4, 2),
        (4, 3, 4, 3),
        (5, 4, 5, 4),
    ):
        diagnostic(*case)


if __name__ == "__main__":
    main()
