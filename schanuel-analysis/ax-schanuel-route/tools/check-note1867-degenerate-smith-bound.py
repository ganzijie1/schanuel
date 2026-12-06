#!/usr/bin/env python3
"""Exact audits for Note 1867; the all-D proof is the Hermite formula."""
from math import comb, factorial
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

X = sp.symbols("X")

def v2(n):
    n, out = abs(int(n)), 0
    while n and n % 2 == 0:
        n //= 2
        out += 1
    return out

def exponential_matrix(D):
    nodes = (0, -1, -2)
    return sp.Matrix(3*D, 3*D, lambda n, c: 0 if n < c % D else
                     comb(n, c % D) * nodes[c // D] ** (n - c % D))

def degenerate_matrix(D):
    def entry(n, c):
        i, j = divmod(c, D)
        if n < j:
            return 0
        z = sum((-1)**k * comb(i, k) * comb(n, j) * (-k)**(n-j)
                for k in range(i + 1))
        assert z % factorial(i) == 0
        return z // factorial(i)
    return sp.Matrix(3*D, 3*D, entry)

def comparison(D):
    C = sp.zeros(3*D)
    block = sp.Matrix([[1, 1, sp.Rational(1, 2)], [0, -1, -1],
                       [0, 0, sp.Rational(1, 2)]])
    for j in range(D):
        for a in range(3):
            for i in range(3):
                C[a*D+j, i*D+j] = block[a, i]
    return C

def cardinal(a, j, D):
    Q = sp.prod((X-b)**D for b in (0, -1, -2) if b != a)
    t = sp.symbols("t")
    inv = sp.series(1 / Q.subs(X, a+t), t, 0, D-j).removeO()
    return sp.Poly(sp.expand((X-a)**j * Q * inv.subs(t, X-a)), X)

def main():
    block = sp.Matrix([[1, 1, sp.Rational(1, 2)], [0, -1, -1],
                       [0, 0, sp.Rational(1, 2)]])
    assert all(x.q == 1 for x in block.inv())
    for D in range(1, 9):
        W, K = exponential_matrix(D), degenerate_matrix(D)
        assert W * comparison(D) == K
        cols = []
        for a in (0, -1, -2):
            for j in range(D):
                H = cardinal(a, j, D)
                cols.append(sp.Matrix([H.nth(n) for n in range(3*D)]))
        hermite = sp.Matrix.hstack(*cols)
        assert W.T * hermite == sp.eye(3*D)
        assert hermite == W.inv().T
        assert all(sp.Rational(2**(2*D-1)*x).q == 1 for x in W.inv())
        assert all(sp.Rational(2**(2*D-1)*x).q == 1 for x in K.inv())
        smith = smith_normal_form(K, domain=sp.ZZ)
        largest = max(v2(x) for x in smith.diagonal())
        assert largest <= 2*D-1
        assert largest == D-1 + v2(factorial(D-1))  # finite audit only
    print("PASS: Note 1867 uniform degenerate Smith denominator bound")

if __name__ == "__main__":
    main()
