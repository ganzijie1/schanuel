#!/usr/bin/env python3
"""Exact symbolic checks for the windowed A1 formulation in Note 1355."""

from __future__ import annotations

import argparse
from sympy import Matrix, Poly, expand, symbols


X, Y, z, U, V = symbols("X Y z U V")


def truncate(poly, B: int):
    result = 0
    for (a, b), coefficient in Poly(expand(poly), U, V).terms():
        if a < B and b < B:
            result += coefficient * U ** a * V ** b
    return expand(result)


def log_series(variable, bound: int):
    return sum((-1) ** (h + 1) * variable ** h / h
               for h in range(1, bound))


def audit(maximum: int):
    phi = Matrix([[z, X], [Y, z]])
    psi = Matrix([[z, -X], [-Y, z]])
    target = (z ** 2 - X * Y) * Matrix.eye(2)
    assert phi * psi == target
    assert psi * phi == target

    checks = 0
    for B in range(1, maximum + 1):
        log_u = log_series(U, 2 * B + 1)
        log_v = log_series(V, 2 * B + 1)
        for a in range(B):
            for b in range(B):
                packet = U ** a * V ** b
                for multiplier in (log_u, log_v):
                    inside = truncate(multiplier * packet, B)
                    exit_part = expand(multiplier * packet - inside)
                    # On a packet already in the window, [M,tau]=M tau-tau M.
                    commutator = expand(
                        multiplier * truncate(packet, B)
                        - truncate(multiplier * packet, B)
                    )
                    assert commutator == exit_part
                    assert truncate(exit_part, B) == 0
                    checks += 1
    return {"A1_factorization": True, "maximum_B": maximum,
            "window_commutators": checks}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=8)
    args = parser.parse_args()
    print(audit(args.maximum))
    print("PASS: A1 matrix factorization and logarithmic window exits")

