#!/usr/bin/env python3
"""Check the universal 2x2 jet which separates the A_d/B_d collision."""

from __future__ import annotations

import argparse

import sympy as sp


def audit(maximum_d: int):
    t, w = sp.symbols("t w")
    reports = []
    for d in range(2, maximum_d + 1):
        # Only terms through deficit d+1 are needed.
        a_series = sp.series(
            w**d * (1 + t*w) ** (-d), w, 0, d + 2
        ).removeO().expand()
        b_series = sp.series(
            w**(d-2) * (1 + t*w) ** (-(d-2))
            * (sp.exp(t*w**2) - 1), w, 0, d + 2
        ).removeO().expand()
        block = sp.Matrix([
            [a_series.coeff(w, d), b_series.coeff(w, d) / t],
            [a_series.coeff(w, d+1) / t,
             b_series.coeff(w, d+1) / t**2],
        ])
        assert block == sp.Matrix([[1, 1], [-d, -(d-2)]])
        assert block.det() == 2
        z = w / (1 + t*w)
        h = (sp.exp(t*w**2) - 1) / t - z**2
        assert sp.simplify(
            (w**(d-2) * (1+t*w)**(-(d-2))
             * (sp.exp(t*w**2)-1) / t)
            - w**d * (1+t*w)**(-d) - z**(d-2)*h
        ) == 0
        next_symbol = sp.limit(h / t, t, 0)
        assert sp.expand(next_symbol) == 2*w**3 + w**4/2
        zsym = sp.symbols("z")
        asym = t*zsym**2/(1-t*zsym)**2
        # The bracket in (3), divided by t*z, has constant term two.
        phi = sum(asym**j/sp.factorial(j+1) for j in range(4))
        bracket = sp.series((1-t*zsym)**-2 * phi - 1,
                            t, 0, 3).removeO().expand()
        unit_trunc = sp.cancel(bracket/(t*zsym))
        assert sp.limit(sp.limit(unit_trunc, t, 0), zsym, 0) == 2
        reports.append((d, int(block.det())))
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-d", type=int, default=20)
    args = parser.parse_args()
    print(audit(args.maximum_d))
    print("PASS: every adjacent A_d/B_d collision has jet determinant 2")
