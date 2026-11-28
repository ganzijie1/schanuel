#!/usr/bin/env python3
"""Exact level-by-level rank audit for short-window 2D Roy packets."""

from __future__ import annotations

import math

import sympy as sp

from check_t4_h3_unsplit_curve_krylov_mapping_cone import (
    U, V, W, Z, derivation_zw, lattice_data, multiplier_grid, q_grid,
    reduce_curve,
)


def jet(P, m, k):
    current = P
    for _ in range(k):
        current = derivation_zw(current)
    return sp.expand(current.subs({Z: m * U + V, W: 3 * 2**m}))


def feature_matrix(A, B, M, K):
    points = [(m, k) for m in range(M + 1) for k in range(K)]
    modes = [(j, r, s) for j in range(B + 1)
             for r in range(A + 1) for s in range(A + 1 - r)]

    def entry(m, k, j, r, s):
        if k < s:
            return 0
        return 3**j * 2 ** (m * j) * m**r * sp.binomial(k, s) * j ** (k - s)

    return sp.Matrix([[entry(m, k, j, r, s) for j, r, s in modes]
                      for m, k in points]), points, modes


def fixed_evaluation_matrix(A, B, M, K, u=2, v=3):
    points = [(m, k) for m in range(M + 1) for k in range(K)]
    sources = [Z**i * W**j for i in range(A + 1) for j in range(B + 1)]
    return sp.Matrix([[jet(P, m, k).subs({U: u, V: v}) for m, k in points]
                      for P in sources])


def universal_curve_matrix(A, B, M, K):
    points = [(m, k) for m in range(M + 1) for k in range(K)]
    sources = [Z**i * W**j for i in range(A + 1) for j in range(B + 1)]
    packets = [[reduce_curve(jet(P, m, k)) for m, k in points] for P in sources]
    mons = sorted({mon for packet in packets for p in packet
                   for mon in sp.Poly(p, U, V).monoms()}, key=lambda x: (sum(x), x))
    rows = []
    for packet in packets:
        coeffs = [dict(sp.Poly(p, U, V).terms()) for p in packet]
        rows.extend([[d.get(mon, 0) for d in coeffs] for mon in mons])
    return sp.Matrix(rows)


def intrinsic_counterexample():
    P = 16 * W * Z**2 - 8 * W * Z + 10 * W + 11 * Z**2 - 6 * Z
    out = []
    for K in (2, 3, 4):
        raw = [sp.expand(h * q) for h in multiplier_grid(0) for q in q_grid(P, 1, K)]
        data = lattice_data([reduce_curve(p) for p in raw])
        assert data is not None
        out.append((K, data["index"], data["covol_sq"], data["log_covol"]))
    assert out[0][1] == 1684 and out[1][1] == 2
    return out


def main():
    print("A B M K | points R D | rank(eval) rank(curve-universal) rank(feature)")
    for A, B, M, K in [(1, 1, 1, 3), (2, 1, 1, 3), (2, 1, 2, 3), (2, 1, 2, 4)]:
        F, points, modes = feature_matrix(A, B, M, K)
        E = fixed_evaluation_matrix(A, B, M, K)
        C = universal_curve_matrix(A, B, M, K)
        R = (A + 1) * (B + 1)
        print(A, B, M, K, "|", len(points), R, len(modes), "|",
              E.rank(), C.rank(), F.rank())
        assert E.rank() <= R
        assert C.rank() <= F.rank()

    print("\nintrinsic counterexample K index log(covol)")
    for K, index, _, logc in intrinsic_counterexample():
        print(K, index, f"{logc:.8f}")


if __name__ == "__main__":
    main()
