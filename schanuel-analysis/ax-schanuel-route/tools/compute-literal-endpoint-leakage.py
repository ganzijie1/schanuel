#!/usr/bin/env python3
"""Literal divided-power cutoff leakage for Notes 217--218.

This computes the *defined* map (1-Pi_T) P(Ehat,Dhat) Pi_T on the last
radial divided-power row for every entry P of the explicit odd
Hilbert--Burch matrix.  It verifies a closed formula and prints the exact
L=3,5,7 blocks.  It deliberately does not invent the quotient called
``bar b_T`` in Note 225, for which no projection matrices are specified.
"""

import math
import sympy as sp

p, q, t = sp.symbols("p q t")
s, X, Y = sp.symbols("s X Y", nonzero=True)


def delta(f):
    """s d/ds with X=u*s^2 and Y=av."""
    return sp.expand(s * sp.diff(f, s) + 2 * X * sp.diff(f, X))


def apply_E(state):
    out = {}
    for n, f in state.items():
        out[n] = out.get(n, 0) + delta(f) - n * f
        out[n + 1] = out.get(n + 1, 0) + (n + 1) * (Y - X) * f
    return {n: sp.expand(f) for n, f in out.items() if f != 0}


def apply_D(state):
    out = {}
    C = X + Y
    for n, f in state.items():
        out[n - 1] = out.get(n - 1, 0) + f / s
        out[n] = out.get(n, 0) + (n - C / s) * f
        out[n + 1] = out.get(n + 1, 0) - (n + 1) * C * f
    return {n: sp.expand(f) for n, f in out.items() if f != 0}


def add_state(dst, src, scalar=1):
    for n, f in src.items():
        dst[n] = dst.get(n, 0) + scalar * f


def apply_polynomial(P, T, g):
    """Apply P(E,D) to g*z^[T-1] and retain only radial orders >=T."""
    ans = {}
    for (i, j), coefficient in sp.Poly(sp.expand(P), p, q).terms():
        state = {T - 1: g}
        for _ in range(i):
            state = apply_E(state)
        for _ in range(j):
            state = apply_D(state)
        add_state(ans, state, coefficient)
    return {n: sp.factor(f) for n, f in ans.items() if n >= T and f != 0}


def closed_quadratic_leakage(P, T, g):
    """Closed formula for every polynomial P of total degree at most two."""
    poly = sp.Poly(sp.expand(P), p, q)
    A = poly.coeff_monomial(p**2)
    B = poly.coeff_monomial(p * q)
    C2 = poly.coeff_monomial(q**2)
    alpha = poly.coeff_monomial(p)
    beta = poly.coeff_monomial(q)
    a = Y - X
    c = X + Y
    n = T - 1
    top2 = T * (T + 1) * (A * a**2 - B * a * c + C2 * c**2) * g
    ee = T * (2 * a * delta(g) + delta(a) * g - (2 * T - 1) * a * g)
    ed = T * (a * (n - c / s) * g - delta(c * g) + (n + 1) * c * g)
    dd = -T * c * ((2 * n + 1) - 2 * c / s) * g
    linear = T * (alpha * a - beta * c) * g
    result = {T: sp.factor(A * ee + B * ed + C2 * dd + linear)}
    if sp.expand(top2) != 0:
        result[T + 1] = sp.factor(top2)
    return {degree: value for degree, value in result.items() if value != 0}


def checkerboard_generators(L):
    k = (L - 1) // 2
    generators = [sp.prod(q - j * t for j in range(3, 2 * L, 2))]
    for h in range(1, k + 1):
        rpart = sp.prod(q - j * t for j in range(2 * h + 3, 2 * L - 2 * h, 2))
        spart = sp.prod(p - j * t for j in range(-2 * h + 3, 2 * h, 2))
        ell = 2 * h * q + (L - 2 * h) * p - L * (2 * h + 1) * t
        generators.append(sp.expand(rpart * spart * ell))
    return generators


def hilbert_burch(L):
    k = (L - 1) // 2
    G = checkerboard_generators(L)
    H = sp.zeros(k + 1, k)
    H[0, 0] = -(p - t) * (2 * q + (L - 2) * p - 3 * L * t)
    H[1, 0] = (q - 3 * t) * (q - (2 * L - 1) * t)
    for h in range(1, k):
        R = (q - (2 * h + 3) * t) * (q - (2 * L - 1 - 2 * h) * t)
        if h == 1:
            S = sp.Rational(4 * L, (L - 2) ** 2) * (p - t) ** 2
        else:
            S = sp.Rational((2 * h) ** 2, (L - 2 * h) ** 2) * (
                p - (2 * h - 1) * t
            ) * (p + (2 * h - 3) * t)
        M = sp.cancel(-(S * G[h - 1] + R * G[h + 1]) / G[h])
        assert sp.denom(M) == 1
        H[h - 1, h], H[h, h], H[h + 1, h] = S, sp.expand(M), R
    return H.applyfunc(lambda entry: sp.expand(entry.subs(t, 1)))


def coefficient_denominator_lcm(H):
    answer = 1
    for entry in H:
        for coefficient in sp.Poly(entry, p, q).coeffs():
            answer = math.lcm(answer, int(sp.denom(coefficient)))
    return answer


for L in (3, 5, 7):
    H = hilbert_burch(L)
    # q_L^- is the only small endpoint order explicitly defined in Note 215.
    T = 2 * L + 1 + (L - 2) // 4 + (1 if L == 5 else 0)
    print(f"L={L} q_L^-={T} denominator_lcm={coefficient_denominator_lcm(H)}")
    print(H)
    for row in range(H.rows):
        for column in range(H.cols):
            P = H[row, column]
            if P == 0:
                continue
            direct = apply_polynomial(P, T, 1)
            closed = closed_quadratic_leakage(P, T, 1)
            assert set(direct) == set(closed)
            for degree in direct:
                assert sp.expand(direct[degree] - closed[degree]) == 0
            print(f"  ({row},{column}) z^[T]   = {closed.get(T, 0)}")
            print(f"  ({row},{column}) z^[T+1] = {closed.get(T + 1, 0)}")

# The formula is not special to g=1.  Check angular/frequency monomials too.
for L in (3, 5, 7):
    T = 2 * L + 1
    for P in hilbert_burch(L):
        if P == 0:
            continue
        for g in (s**2 * X, s ** -1 * X * Y, X**2 + s * Y):
            direct = apply_polynomial(P, T, g)
            closed = closed_quadratic_leakage(P, T, g)
            assert set(direct) == set(closed)
            assert all(sp.expand(direct[n] - closed[n]) == 0 for n in direct)

print("PASS: every defined literal L=3,5,7 divided-power leakage block matches.")
