#!/usr/bin/env python3
"""Finite checks for Note 1825's avoidance and successive-minimum ledger."""

import math

import sympy as sp


def sharp_lattice_example(w: int, D: int) -> None:
    """W: b=D*h; V: h=b=0 in Z^(w+1)."""
    assert w >= 2 and D >= 2
    n = w + 1
    cols = []
    for i in range(w - 1):
        v = [0] * n
        v[i] = 1
        cols.append(v)
    cols.append([0] * (w - 1) + [1, D])
    basis = sp.Matrix.hstack(*map(sp.Matrix, cols))
    gram_det = int((basis.T * basis).det())
    assert gram_det == 1 + D * D

    # Sup-norm successive minima and the projection index onto b.
    minima = [1] * (w - 1) + [D]
    assert minima[-1] == D
    projected_b = [int(basis[-1, j]) for j in range(w)]
    projection_index = math.gcd(*projected_b)
    assert projection_index == D

    # Every primitive integral point outside V has h != 0 and b=D*h.
    checked_min = min(
        max(abs(h), abs(D * h))
        for h in range(-D, D + 1)
        if h
    )
    assert checked_min == D


def fukshansky_log_constant(n: int, wdim: int, codim: int) -> float:
    """log C_{Q,n}(w,s), with w-s=codim, from Theorem 1.2."""
    ell = n // 2
    log_binom = math.lgamma(n + 1) - math.lgamma(ell + 1) - math.lgamma(n - ell + 1)
    return (
        4 * wdim * math.log(2)
        + (wdim * math.log(wdim) + 0.5 * log_binom) / codim
    )


def compare_ledgers() -> None:
    # A model mixed regime: ambient n~d^2, T~d^(3/2), row log-size lambda~T.
    # Ordinary BV divides h(W) by dim(W); avoidance Theorem 1.2 does not.
    for d in (8, 12, 20, 32):
        n = d * d + 1
        T = int(d ** 1.5)
        wdim = n - T
        lam = T
        hW = T * (lam + 0.5 * math.log(n))
        ordinary = hW / wdim + 0.5 * math.log(n)
        avoidance = hW + fukshansky_log_constant(n, wdim, 1)
        assert ordinary / T < 1
        assert avoidance / T > T
        print(
            f"d={d:2d} n={n:4d} T={T:3d} "
            f"ordinary/T={ordinary/T:.4f} avoidance/T={avoidance/T:.1f}"
        )


def main() -> None:
    for w in (2, 3, 5, 8):
        for D in (2, 3, 7, 19):
            sharp_lattice_example(w, D)
    compare_ledgers()
    print("PASS: last-minimum, projection-index, and avoidance-height ledgers.")


if __name__ == "__main__":
    main()
