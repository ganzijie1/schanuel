#!/usr/bin/env python3
"""Exact checks for single-prime confluent high-precision pairing."""

from math import comb, factorial
from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_derivative_orbit_high_precision_theta_pairing import (
    exact_order_vector,
    precision_quotient,
    x_order,
)
from check_t4_derivative_topconormal_multiplicity import invariant_derivative_matrix


X = sp.symbols("X")


def hasse(poly: sp.Poly, k: int) -> sp.Poly:
    return sp.Poly(sp.diff(poly.as_expr(), X, k) / factorial(k), X)


def high_tails(A: int, B: int, r: int, nu: int):
    T = nu - 2 * r + 1
    seed = exact_order_vector(A, B, nu)
    D_op = invariant_derivative_matrix(A, B)
    out = []
    for h in range(r):
        quotient = precision_quotient(D_op**h * seed, A, B, T, r, nu + 1)
        tail, remainder = sp.div(quotient, sp.Poly(X**r, X))
        assert remainder.is_zero
        out.append(tail)
    return out


def hasse_matrix(polys, levels, point):
    def value(poly, k):
        derivative = hasse(poly, k)
        return derivative.as_expr() if point == X else derivative.eval(point)

    return sp.Matrix([[value(poly, k) for poly in polys] for k in levels])


def translation_matrix(n: int, p: int):
    return sp.Matrix(
        [[comb(j, k) * p ** (j - k) if j >= k else 0 for j in range(n)] for k in range(n)]
    )


def packet_check(A: int, B: int, r: int, nu: int):
    tails = high_tails(A, B, r, nu)
    assert [x_order(poly) for poly in tails] == list(reversed(range(r)))
    D_tail = B + 2 * r - 1
    assert all(poly.degree() <= D_tail for poly in tails)

    W = sp.Poly(hasse_matrix(tails, range(r), X).det(), X)
    assert W.eval(0) != 0
    assert W.degree() <= r * D_tail - r * (r - 1) // 2

    den = sp.ilcm(*[coefficient.q for poly in tails for coefficient in poly.all_coeffs()])
    cleared = [sp.Poly(den * poly.as_expr(), X) for poly in tails]
    W0 = int(hasse_matrix(cleared, range(r), 0).det())
    assert W0 != 0

    p = int(sp.nextprime(max(nu + 1, 2)))
    while W0 % p == 0:
        p = int(sp.nextprime(p))
    boundary = hasse_matrix(cleared, range(r), p)
    assert boundary.det() != 0
    assert int(boundary.det()) % p == W0 % p != 0

    clean = translation_matrix(r, p)
    assert clean.det() == 1
    paired = sp.diag(clean, boundary)
    assert paired.rank() == 2 * r

    full = translation_matrix(2 * r, p)
    inverse = translation_matrix(2 * r, -p)
    assert full.det() == 1
    assert full * inverse == sp.eye(2 * r)

    # Hasse Leibniz divisibility for a literal polynomial packet.
    a = nu + 3
    E = sp.Poly(3 - 2 * X + 5 * X**2 + X**4, X)
    H = sp.Poly(X**a * E.as_expr(), X)
    for k in range(r):
        value = int(hasse(H, k).eval(p))
        assert value % p ** (a - k) == 0

    return W.degree(), p, boundary.det(), W0


def main():
    samples = ((3, 4, 3, 10), (4, 5, 4, 14), (2, 4, 2, 8))
    results = [packet_check(*sample) for sample in samples]
    print(f"single-prime confluent packets: {results}")
    print("high-tail Hasse Wronskian and p-unit selection: PASS")
    print("clean and shared-halo Hasse translations are unimodular: PASS")
    print("same-label confluent paired rank 2r: PASS")
    print("MULTINODE_FOLD_REQUIRED=FALSE")
    print("RAW_SOURCE_SINGLE_PRIME_WEIGHTED_HALO_BRIDGE=OPEN")
    print("REPEATED_ACTUAL_T2_LINE_BRIDGE=PROVED_IN_SEPARATE_CHECKER")


if __name__ == "__main__":
    main()
