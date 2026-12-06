#!/usr/bin/env python3
"""Exact audit of the unsaturated codimension-two D-block.

For the Hermite block q, n=2q+1.  The new active chart packet is

    A_q = {D^-_r : 1 <= r <= q} union {D^+_r : 2 <= r <= q}.

With columns in decreasing-a chart order
D^-_1,(D^+_2,D^-_2),... and coefficient rows
n+2,...,n+2q, its initial polynomial minor has determinant
(-1)^(q-1).  Summing packets q=1,...,h gives h^2 columns and total
sign (-1)^(h(h-1)/2).

This checks an exact integer identity.  It is not a finite-field rank test
and it does not claim that the later transition/plateau convolution has
already been inverted.
"""

from __future__ import annotations

import argparse

import sympy as sp


p = sp.Symbol("p")


def poly(q: int, r: int, sign: str) -> sp.Poly:
    n = 2 * q + 1
    if sign == "-":
        a = n - r - 1
    elif sign == "+":
        a = n - r
    else:
        raise ValueError(sign)
    return sp.Poly((p - 1) ** (a + r) * (p + 1) ** r * p ** (n - a), p)


def packet(q: int, first_r: int = 1) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = [(first_r, "-")]
    for r in range(first_r + 1, q + 1):
        out.extend(((r, "+"), (r, "-")))
    return out


def initial_minor(q: int, first_r: int = 1) -> sp.Matrix:
    n = 2 * q + 1
    rows = range(n + 2 * first_r, n + 2 * q + 1)
    cols = [poly(q, r, sign) for r, sign in packet(q, first_r)]
    return sp.Matrix([[f.nth(deg) for f in cols] for deg in rows])


def chart(q: int) -> list[tuple[int, int]]:
    n = 2 * q + 1
    return ([(a, 0) for a in range(n + 1)]
            + [(n - r, r) for r in range(1, q + 1)]
            + [(n - r - 1, r) for r in range(1, q + 1)])


def audit(max_q: int) -> None:
    cumulative = 0
    cumulative_det = 1
    for q in range(1, max_q + 1):
        c = chart(q)
        low = [(a, r) for a, r in c if a + r < 2]
        assert low == [(0, 0), (1, 0)], (q, low)

        active = packet(q)
        assert len(active) == 2 * q - 1
        M = initial_minor(q)
        det = int(M.det())
        expected = (-1) ** (q - 1)
        assert det == expected, (q, det, expected, M)

        cumulative += len(active)
        cumulative_det *= det
        assert cumulative == q * q
        assert cumulative_det == (-1) ** (q * (q - 1) // 2)
        print(
            f"q={q:2d} packet={len(active):2d} cumulative={cumulative:3d} "
            f"det(M_q)={det:+d} det(L_q)={cumulative_det:+d}"
        )

    # At causal depth h on page s, the actual labels are the diagonal
    # truncations q=r0,...,s with r0=s-h+1, rather than the complete
    # packets q=1,...,h.  They have the same odd sizes and signs.
    for s in range(1, max_q + 1):
        for h in range(1, s + 1):
            r0 = s - h + 1
            size = 0
            det = 1
            for q in range(r0, s + 1):
                M = initial_minor(q, r0)
                expected = (-1) ** (q - r0)
                assert M.det() == expected
                size += M.rows
                det *= expected
            assert size == h * h
            assert det == (-1) ** (h * (h - 1) // 2)

    print("PASS over Z: active odd packets, square counts, and signs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-q", type=int, default=8)
    args = parser.parse_args()
    audit(args.max_q)
