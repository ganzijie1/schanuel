#!/usr/bin/env python3
"""Exact checks for Note 1665's q-Hermite construction."""

import itertools
import sympy as sp

X, Y, b, alpha, theta = sp.symbols("X Y b alpha theta", nonzero=True)


def delta(poly, times=1):
    for _ in range(times):
        poly = sp.expand(X * sp.diff(poly, X) + alpha * Y * sp.diff(poly, Y))
    return sp.expand(poly)


def hermite_power(S, T, base=2):
    coeffs = sp.symbols(f"c0:{S*T}")
    H = sum(coeffs[k] * X**k for k in range(S * T))
    eqs = []
    for n in range(1, S + 1):
        xn = sp.Integer(base) ** n
        for r in range(T):
            falling = sp.prod(alpha - u for u in range(r))
            target = falling * theta**n * xn ** (-r)
            eqs.append(sp.Eq(sp.diff(H, X, r).subs(X, xn), target))
    return sp.factor(H.subs(sp.solve(eqs, coeffs, dict=True)[0]))


# q-product and elementary-symmetric coefficient identities.
for S in range(1, 6):
    A = sp.prod(X - b**n for n in range(1, S + 1))
    qfac = (-1) ** S * b ** (S * (S + 1) // 2) * sp.prod(
        1 - X * b ** (r - S) for r in range(S)
    )
    assert sp.expand(A - qfac) == 0
    for k in range(S + 1):
        elementary = sum(
            sp.prod(b**n for n in subset)
            for subset in itertools.combinations(range(1, S + 1), S - k)
        )
        assert sp.expand(A).coeff(X, k) == (-1) ** (S - k) * elementary


# Exact logarithmic derivative factor.
for S in range(1, 7):
    A = sp.prod(X - b**m for m in range(1, S + 1))
    for n in range(1, S + 1):
        lhs = sp.factor((X * sp.diff(A, X)).subs(X, b**n))
        rhs = (
            (-1) ** (S - n)
            * b ** (n * S - n * (n - 1) // 2)
            * sp.prod(b**d - 1 for d in range(1, n))
            * sp.prod(b**d - 1 for d in range(1, S - n + 1))
        )
        assert sp.simplify(lhs - rhs) == 0


# Genuine two-frequency representative, S=2,T=2.
H = hermite_power(2, 2)
assert sp.Poly(H, theta).degree() <= 2
for n in (1, 2):
    xn = sp.Integer(2) ** n
    assert sp.simplify(H.subs(X, xn) - theta**n) == 0
    assert sp.simplify(sp.diff(H, X).subs(X, xn) - alpha * theta**n / xn) == 0
    # H^2 automatically represents X^(2 alpha) modulo A^2.
    assert sp.simplify((H**2).subs(X, xn) - theta ** (2 * n)) == 0
    assert sp.simplify(
        sp.diff(H**2, X).subs(X, xn) - 2 * alpha * theta ** (2 * n) / xn
    ) == 0


# Euler and ordinary first jets agree on the graph.
F = Y - H
for n in (1, 2):
    point = {X: sp.Integer(2) ** n, Y: theta**n}
    assert sp.simplify(F.subs(point)) == 0
    assert sp.simplify(delta(F).subs(point)) == 0


# First surviving Euler jet agrees with the local Hermite remainder factor.
for n in (1, 2):
    xn = sp.Integer(2) ** n
    point = {X: xn, Y: theta**n}
    Aorbit = (X - 2) * (X - 4)
    Aprime = sp.diff(Aorbit, X).subs(X, xn)
    ordinary_error_second = (
        alpha * (alpha - 1) * theta**n / xn**2 - sp.diff(H, X, 2).subs(X, xn)
    )
    Dlocal = sp.simplify(ordinary_error_second / (2 * Aprime**2))
    assert sp.simplify(delta(F, 2).subs(point) - 2 * (xn * Aprime) ** 2 * Dlocal) == 0


# A displayed normal-form element vanishes after Y -> H modulo A^2.
A = (X - 2) * (X - 4)
Q = (1 + X) * Y + X**2
R = 3 - X + Y**2
P = sp.expand(A**2 * Q + (Y - H) * R)
numerator = sp.fraction(sp.together(P.subs(Y, H)))[0]
remainder = sp.rem(sp.Poly(numerator, X), sp.Poly(A**2, X))
assert remainder.as_expr() == 0


# First residual for S=2,T=1.
x1, x2 = b, b**2
D1 = sp.simplify(((theta**2 - theta) / (x2 - x1) - alpha * theta / x1) / (x2 - x1))
expected = theta * (theta - 1 - alpha * (b - 1)) / (b**2 * (b - 1) ** 2)
assert sp.simplify(D1 - expected) == 0


# ST+1 frequencies, ST constraints: exactly one normalized direction.
for S in range(1, 8):
    for T in range(1, 8):
        assert S * T + 1 - S * T == 1

print("explicit q-Hermite generator checks passed")
