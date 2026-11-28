#!/usr/bin/env python3
"""Verify the exact m/k recurrences of the corrected Roy jet grid."""

import sympy as sp

from check_t4_h3_unsplit_curve_krylov_mapping_cone import (
    U, V, W, Z, dense_polynomial, derivation_zw, reduce_curve,
)


T = sp.symbols("T")


def jet(P, m, k):
    current = P
    for _ in range(k):
        current = derivation_zw(current)
    return sp.expand(current.subs({Z: m * U + V, W: 3 * 2**m}))


def coeffs(poly):
    p = sp.Poly(poly, T)
    return [p.nth(i) for i in range(p.degree() + 1)]


def check(A, B):
    P = dense_polynomial(A, B)
    R = (A + 1) * (B + 1)
    chi_k = sp.expand(sp.prod((T - j) ** (A + 1) for j in range(B + 1)))
    chi_m = sp.expand(sp.prod((T - 2**j) ** (A + 1) for j in range(B + 1)))
    ck, cm = coeffs(chi_k), coeffs(chi_m)
    assert len(ck) == len(cm) == R + 1

    for m in range(3):
        for n in range(2):
            relation = sp.expand(sum(ck[t] * jet(P, m, n + t) for t in range(R + 1)))
            assert relation == 0
            assert reduce_curve(relation) == 0

    for k in range(3):
        for n in range(2):
            relation = sp.expand(sum(cm[t] * jet(P, n + t, k) for t in range(R + 1)))
            assert relation == 0
            assert reduce_curve(relation) == 0

    print(f"A={A} B={B} order={R} chi_k={chi_k} chi_m={chi_m}")


if __name__ == "__main__":
    check(1, 1)
    check(2, 1)
