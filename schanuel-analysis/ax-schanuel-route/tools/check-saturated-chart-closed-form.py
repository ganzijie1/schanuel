#!/usr/bin/env python3
"""Check the closed saturated-chart formula and its unimodular determinant."""

import sympy as sp


def audit(q: int):
    p = sp.symbols("p")
    n = 2*q+1
    chart = ([(a, 0) for a in range(n+1)]
             + [(a, r) for r in range(1, q+1)
                for a in (n-r, n-r-1)])
    polys = [sp.Poly((p-1)**(a+r)*(p+1)**r*p**(n-a), p)
             for a, r in chart]
    matrix = sp.Matrix(2*n, 2*n,
                       lambda i, j: polys[j].coeff_monomial(p**i))
    determinant = int(matrix.det())
    assert abs(determinant) == 1
    for r in range(1, q+1):
        top = sp.Matrix([[r-n, 1], [r-n+1, 1]])
        assert top.det() == -1
    return {"n": n, "columns": len(chart), "determinant": determinant}


if __name__ == "__main__":
    for q in range(0, 9):
        print(audit(q))
    print("PASS: the closed chart is unimodular against the monomial basis")
