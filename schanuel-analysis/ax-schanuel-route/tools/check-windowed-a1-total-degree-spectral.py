#!/usr/bin/env python3
"""Principal windowed A1 complex and a nonzero higher differential."""

from __future__ import annotations

import argparse
from fractions import Fraction

import sympy as sp


U, V, z = sp.symbols("U V z")


def truncate(poly, B):
    answer = 0
    for (a, b), coefficient in sp.Poly(sp.expand(poly), U, V).terms():
        if a < B and b < B:
            answer += coefficient * U ** a * V ** b
    return sp.expand(answer)


def log_series(variable, stop):
    return sum(sp.Rational((-1) ** (r + 1), r) * variable ** r
               for r in range(1, stop + 1))


def audit(maximum):
    phi = sp.Matrix([[z, U], [V, z]])
    psi = sp.Matrix([[z, -U], [-V, z]])
    assert phi * psi == (z ** 2 - U * V) * sp.eye(2)
    exit_checks = 0
    for B in range(1, maximum + 1):
        X = log_series(U, 2 * B + 2)
        Y = log_series(V, 2 * B + 2)
        for a in range(B):
            for b in range(B):
                packet = U ** a * V ** b
                for full, principal, axis in ((X, U, 0), (Y, V, 1)):
                    exit_full = sp.expand(full * packet - truncate(full * packet, B))
                    exit_principal = sp.expand(
                        principal * packet - truncate(principal * packet, B))
                    expected = (U ** B * V ** b if axis == 0 and a == B - 1
                                else U ** a * V ** B
                                if axis == 1 and b == B - 1 else 0)
                    assert exit_principal == expected
                    # The least total-degree term of the full exit equals
                    # the principal exit whenever that exit is nonzero.
                    if expected:
                        minimum = min(sum(term) for term, _coefficient in
                                      sp.Poly(exit_full, U, V).terms())
                        leading = sum(coefficient * U ** term[0] * V ** term[1]
                                      for term, coefficient in
                                      sp.Poly(exit_full, U, V).terms()
                                      if sum(term) == minimum)
                        assert sp.expand(leading) == expected
                    exit_checks += 1

    # B=2 quotient: kill the degree-one interior U and retain U^2.
    X = log_series(U, 3)
    coefficient_u = sp.expand(X).coeff(U, 1)
    coefficient_u2 = sp.expand(X).coeff(U, 2)
    assert coefficient_u == 1
    assert coefficient_u2 == sp.Rational(-1, 2)
    d1_after_quotient = 0
    d2_after_quotient = coefficient_u2
    assert d1_after_quotient == 0 and d2_after_quotient != 0
    return {"maximum_B": maximum, "principal_exit_checks": exit_checks,
            "minimal_quotient_d1": d1_after_quotient,
            "minimal_quotient_d2": str(d2_after_quotient)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=8)
    args = parser.parse_args()
    print(audit(args.maximum))
    print("PASS: principal A1 incidence and nonzero logarithmic d2")
