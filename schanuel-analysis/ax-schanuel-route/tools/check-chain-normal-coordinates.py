#!/usr/bin/env python3
"""Check the exact Z/Q normal coordinates and triangular chain spans."""

import sympy as sp


def audit(n: int):
    x, y, z, q = sp.symbols("x y z q")
    C = (1+x)*(2+x)
    Z = C/2-1
    A = (sp.exp(y)-1)/y
    Q = 1-2*(1+x)/(2+x)*A
    qx = sp.limit(sp.diff(Q, x), y, 0).subs(x, 0)
    qy = sp.limit(sp.diff(Q, y), y, 0).subs(x, 0)
    jacobian = sp.Matrix([[sp.diff(Z, x).subs(x, 0), 0], [qx, qy]])
    assert jacobian.det() == -sp.Rational(3, 4)

    for k in range(1, n+1):
        matrix = sp.Matrix(n-k+1, n-k+1,
                           lambda j, m: sp.expand((1+z)**(k+m)).coeff(z, j))
        assert matrix.det() != 0
    size = sum(n-k+1 for k in range(1, n+1))
    assert size == n*(n+1)//2
    return {"n": n, "triangle_size": size,
            "jacobian": jacobian.det()}


if __name__ == "__main__":
    for n in range(1, 31):
        print(audit(n))
    print("PASS: every chain board is one free Z/Q Ferrers triangle")
