#!/usr/bin/env python3
"""Exact checks for Note 1671; no floating-point evidence is used."""

from fractions import Fraction
from math import factorial
import sympy as sp


def falling(z, n):
    return sp.prod(z - k for k in range(n))


def divided_power(nodes, beta):
    m = len(nodes)
    tab = [[sp.Rational(0) for _ in range(m)] for _ in range(m)]
    for i, x in enumerate(nodes):
        tab[i][0] = x ** beta
    for j in range(1, m):
        for i in range(m - j):
            if nodes[i] == nodes[i + j]:
                x = nodes[i]
                tab[i][j] = falling(beta, j) * x ** (beta - j) / factorial(j)
            else:
                tab[i][j] = ((tab[i + 1][j - 1] - tab[i][j - 1])
                             / (nodes[i + j] - nodes[i]))
    return sp.factor(tab[0][m - 1])


def check_density_ratio():
    S, T = sp.symbols("S T", integer=True, positive=True)
    assert sp.simplify(S * T / T - S) == 0


def check_andreief_factorial():
    # Exact finite-measure Cauchy--Binet check, including the 1/k! factor.
    points = [(sp.Rational(1, 4), sp.Rational(3, 4)),
              (sp.Rational(1, 2), sp.Rational(1, 2)),
              (sp.Rational(4, 5), sp.Rational(1, 5))]
    weights = [sp.Rational(2, 7), sp.Rational(1, 3), sp.Rational(8, 21)]
    f = lambda i, u: u[i]
    g = lambda j, u: (u[0] + 2*u[1]) ** (j + 1)
    moment = sp.Matrix(2, 2, lambda i, j:
        sum(w*f(i,u)*g(j,u) for w,u in zip(weights, points)))
    rhs = 0
    for a, ua in enumerate(points):
        for b, ub in enumerate(points):
            F = sp.Matrix([[f(i, ua), f(i, ub)] for i in range(2)])
            G = sp.Matrix([[g(j, ua), g(j, ub)] for j in range(2)])
            rhs += weights[a]*weights[b]*F.det()*G.det()/2
    assert sp.factor(moment.det() - rhs) == 0


def check_two_centres():
    t1, t2, x1, x2 = sp.symbols("t1 t2 x1 x2")
    U = sp.Matrix([[1 - t1, 1 - t2], [t1, t2]])
    L1 = x1 * (1 - t1) + x2 * t1
    L2 = x1 * (1 - t2) + x2 * t2
    assert sp.factor(U.det() - (L2 - L1) / (x2 - x1)) == 0

    q, a, theta = sp.symbols("q a theta", nonzero=True)
    def pair(beta, value):
        return (((value - 1) / (q - 1) - beta) / (q - 1),
                (beta * value / q - (value - 1) / (q - 1)) / (q - 1))
    d11, d21 = pair(a, theta)
    d12, d22 = pair(2 * a, theta**2)
    got = sp.factor(d11 * d22 - d12 * d21)
    want = -a * (theta - 1) * (2*a*q*theta - 2*a*theta - q*theta
            + q - theta**2 + theta) / (q * (q - 1)**3)
    assert sp.factor(got - want) == 0


def check_three_centre_sign_change():
    neg = [(Fraction(1,20), Fraction(3,10), Fraction(13,20)),
           (Fraction(1,10), Fraction(1,20), Fraction(17,20)),
           (Fraction(1,20), Fraction(1,20), Fraction(9,10))]
    pos = [(Fraction(9,10), Fraction(1,20), Fraction(1,20)),
           (Fraction(1,20), Fraction(9,10), Fraction(1,20)),
           (Fraction(1,20), Fraction(1,20), Fraction(9,10))]
    def inspect(cols):
        mat = sp.Matrix.hstack(*[sp.Matrix(c) for c in cols])
        levels = [sum(sp.Rational(i+1)*u for i,u in enumerate(c)) for c in cols]
        assert levels == sorted(levels) and all(u > 0 for c in cols for u in c)
        return levels, sp.factor(mat.det())
    levels, det = inspect(neg)
    assert levels == [sp.Rational(13,5), sp.Rational(11,4), sp.Rational(57,20)]
    assert det == -sp.Rational(1,80)
    assert inspect(pos)[1] > 0


def check_small_cases():
    expected = {
        (2,1): sp.Rational(5**2*11, 2**17*31**3),
        (2,2): sp.Rational(3**2*5**4*87257, 2**43*11*13*31**7),
        (3,1): sp.Rational(3**6*5**7, 2**53*11**3*31**8),
        (3,2): sp.Rational(5**16*191*307*2095653193,
                           2**129*7*11**9*13*19*23*31**17),
    }
    b, alpha = sp.Integer(32), sp.Rational(2,5)
    for (S,T), want in expected.items():
        xs = [b**(n+1) for n in range(S)]
        rows = []
        for n in range(S):
            nodes = []
            for m,x in enumerate(xs):
                nodes.extend([x] * (T + int(m == n)))
            rows.append([divided_power(nodes, j*alpha) for j in range(1,S+1)])
        raw = sp.factor(sp.Matrix(rows).det())
        N = S*T
        cols = sp.prod(falling(j*alpha,N)/factorial(N) for j in range(1,S+1))
        assert sp.factor(raw/cols) == want and want > 0
        if (S,T) == (3,1):
            assert raw < 0 and cols < 0


if __name__ == "__main__":
    check_density_ratio()
    check_andreief_factorial()
    check_two_centres()
    check_three_centre_sign_change()
    check_small_cases()
    print("Note 1671 checks passed: normalization, S=2 sign, S=3 counterexample, exact table.")
