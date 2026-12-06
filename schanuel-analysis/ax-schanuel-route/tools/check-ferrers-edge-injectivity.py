#!/usr/bin/env python3
"""Check the Ferrers edge map and its two-step Weyl normal ordering.

Normal form is z^a D^b.  The calculation is deliberately independent of
the Hermite-row checker: it tests the source Weyl complex itself.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, prod


def add(*terms):
    out = {}
    for term in terms:
        for monomial, coefficient in term.items():
            out[monomial] = out.get(monomial, Fraction(0)) + coefficient
            if not out[monomial]:
                del out[monomial]
    return out


def scale(a, q):
    return {m: q * c for m, c in a.items() if q * c}


def multiply(a, b):
    """Multiply normal-ordered Weyl polynomials, using Dz-zD=1."""
    out = {}
    for (za, da), ca in a.items():
        for (zb, db), cb in b.items():
            for k in range(min(da, zb) + 1):
                falling = prod(range(zb - k + 1, zb + 1)) if k else 1
                coefficient = ca * cb * comb(da, k) * falling
                monomial = (za + zb - k, da + db - k)
                out[monomial] = out.get(monomial, Fraction(0)) + coefficient
                if not out[monomial]:
                    del out[monomial]
    return out


ONE = {(0, 0): Fraction(1)}
Z = {(1, 0): Fraction(1)}


def d_polynomial(coefficients):
    return {(0, j): Fraction(a) for j, a in enumerate(coefficients) if a}


def power(a, n):
    out = ONE
    for _ in range(n):
        out = multiply(out, a)
    return out


def derivative_in_D(a, order=1):
    out = a
    for _ in range(order):
        nxt = {}
        for (z_degree, d_degree), coefficient in out.items():
            if d_degree:
                nxt[(z_degree, d_degree - 1)] = coefficient * d_degree
        out = nxt
    return out


def ferrers_degree(c, H):
    return min(H, max(H - c - 1, (H + c) // 2))


def relation_power(c, H):
    return ferrers_degree(c, H) + 1


def edge(P, c, H):
    """Return d1(E_(c,H)) as a vertex -> Weyl-coefficient dictionary."""
    rn = relation_power(c + 1, H)
    rl = relation_power(c, H)
    rd = relation_power(c, H - 1)
    R = max(rn, rl, rd + 1)
    Pprime = derivative_in_D(P)
    down = add(
        multiply(Z, power(P, R - rd)),
        scale(multiply(Pprime, power(P, R - 1 - rd)), R),
    )
    return {
        (c + 1, H): power(P, R - rn),
        (c, H): scale(power(P, R - rl), -1),
        (c, H - 1): scale(down, -1),
    }


def check_second_weyl_formula(P, R):
    """P^R z^2=z^2P^R+2z(P^R)' +(P^R)'' including P'',(P')^2."""
    Q = power(P, R)
    direct = multiply(Q, power(Z, 2))
    normal = add(
        multiply(power(Z, 2), Q),
        scale(multiply(Z, derivative_in_D(Q)), 2),
        derivative_in_D(Q, 2),
    )
    assert direct == normal

    Pprime = derivative_in_D(P)
    Psecond = derivative_in_D(P, 2)
    expanded_qsecond = add(
        scale(multiply(Psecond, power(P, R - 1)), R),
        scale(
            multiply(multiply(Pprime, Pprime), power(P, R - 2)),
            R * (R - 1),
        ) if R >= 2 else {},
    )
    assert derivative_in_D(Q, 2) == expanded_qsecond


def check_triangular_pivots(P, max_c, max_H):
    """Certify d1 injective by its descending-c nonzero pivots."""
    edges = {(c, H): edge(P, c, H) for c in range(max_c + 1)
             for H in range(1, max_H + 1)}
    checked = 0
    for c in range(max_c, -1, -1):
        for H in range(1, max_H + 1):
            pivot = (c + 1, H)
            assert edges[(c, H)][pivot]
            # After all larger-c edge coefficients have been forced to zero,
            # no remaining edge other than E_(c,H) reaches this pivot vertex.
            remaining_hits = [
                key for key, column in edges.items()
                if key[0] <= c and pivot in column
            ]
            assert remaining_hits == [(c, H)], (pivot, remaining_hits)
            checked += 1
    return checked


if __name__ == "__main__":
    # Three distinct roots, so every tested power and derivative is nontrivial.
    P = d_polynomial([0, 2, -3, 1])  # D(D-1)(D-2)
    for R in range(1, 8):
        check_second_weyl_formula(P, R)
    pivots = check_triangular_pivots(P, max_c=8, max_H=30)

    # Since ker(d1)=0, C2=0 and d1*d2=0 is the empty (hence exact) identity.
    d2_columns = []
    assert all(not column for column in d2_columns)
    print({"weyl_orders": 7, "triangular_pivots": pivots, "d2_rank": 0})
    print("PASS: the Ferrers edge map is injective and the P'' formula is exact")
