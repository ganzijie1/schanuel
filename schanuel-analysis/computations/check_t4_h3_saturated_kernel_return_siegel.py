#!/usr/bin/env python3
"""Exact counterfamily for nonzero returns from a saturated integer kernel."""

from __future__ import annotations

import math

import sympy as sp

from check_t4_h3_unsplit_curve_krylov_mapping_cone import det_divisor


def chain_pair(r: int, H: int, zero_directions: int):
    """B imposes x_i=H*x_(i+1); extra coordinates are free."""
    n = r + 1 + zero_directions
    B = sp.zeros(r, n)
    for i in range(r):
        B[i, i] = 1
        B[i, i + 1] = -H
    c = sp.zeros(1, n)
    c[0, 0] = 1
    A = c.col_join(B)
    return A, B, c


def audit(r: int, H: int, q: int):
    A, B, c = chain_pair(r, H, q)
    delta_b = det_divisor(B)
    delta_a = det_divisor(A)
    assert delta_b == 1
    assert delta_a == H**r

    chain = sp.Matrix([H ** (r - i) for i in range(r + 1)] + [0] * q)
    assert B * chain == sp.zeros(r, 1)
    assert (c * chain)[0] == H**r

    extras = []
    for j in range(q):
        e = sp.zeros(r + 1 + q, 1)
        e[r + 1 + j, 0] = 1
        assert B * e == sp.zeros(r, 1) and (c * e)[0] == 0
        extras.append(e)

    norm_sq = int((chain.T * chain)[0])
    # Every kernel vector is an integer combination of the chain vector and
    # the extra unit vectors.  A nonzero return forces a nonzero chain
    # coefficient, so both the return and norm lower bounds are exact.
    assert norm_sq == sum(H ** (2 * i) for i in range(r + 1))
    return delta_a, norm_sq, len(extras)


def main():
    print("r H zero_dirs | adjacent_index | min_return | min_returning_norm")
    for args in [(2, 5, 1), (3, 5, 5), (4, 7, 12)]:
        r, H, q = args
        a, norm_sq, short = audit(r, H, q)
        print(r, H, q, "|", a, "|", H**r, "|", f"sqrt({norm_sq})")
        assert short == q

    # Arbitrary p-adic depth despite a completely saturated boundary map.
    p, h, r = 2, 6, 4
    a, _, _ = audit(r, p**h, 8)
    assert a == p ** (h * r)
    print("p-adic example: Delta(B)=1, v_p(a)=", h * r)


if __name__ == "__main__":
    main()
