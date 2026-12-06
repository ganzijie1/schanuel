#!/usr/bin/env python3
"""Formal checks for the first-Bockstein Krylov identity of Note 1514."""

from __future__ import annotations

from math import comb

import sympy as sp


def main() -> None:
    Q, C = sp.symbols("Q C")
    for p in (2, 3, 5, 7, 11):
        X = p * C - Q
        for r in range(1, 9):
            geometric = sum(X ** (r - 1 - j) * (-Q) ** j for j in range(r))
            exact = sp.expand((X**r - (-Q) ** r) / p - C * geometric)
            assert exact == 0
            quotient = sp.Poly(sp.expand(C * geometric), C, Q)
            reduced = sum(
                (int(coefficient) % p) * C**monomial[0] * Q**monomial[1]
                for monomial, coefficient in quotient.terms()
            )
            target = sp.expand(r * C * (-Q) ** (r - 1))
            assert sp.Poly(reduced - target, C, Q, modulus=p).is_zero

            # Q^r=(delta^p-delta)^r uses only leaf orders <= pr.
            orders = [r + (p - 1) * j for j in range(r + 1) if comb(r, j)]
            assert min(orders) == r and max(orders) == p * r
    print("PASS: exact difference quotient, mod-p Krylov row, and contact-order bound")


if __name__ == "__main__":
    main()
