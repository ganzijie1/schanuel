#!/usr/bin/env python3
"""Check the exact multilevel finite-difference identity in the Q-symbol."""

from __future__ import annotations

import argparse
from math import comb

import sympy as sp


R, Q = sp.symbols("R Q")


def audit(maximum):
    reports = []
    for v in range(1, maximum + 1):
        polynomial = sum((-1) ** j * comb(v, j) * R ** j
                         for j in range(v + 1))
        assert sp.expand(polynomial.subs(R, 1 - Q)) == Q ** v
        deletion_constants = []
        for dropped in range(v + 1):
            deleted = polynomial - (-1) ** dropped * comb(v, dropped) * R ** dropped
            constant = sp.expand(deleted.subs(R, 1 - Q)).coeff(Q, 0)
            assert constant == -(-1) ** dropped * comb(v, dropped)
            assert constant != 0
            deletion_constants.append(int(constant))
        reports.append({"v": v,
                        "coefficients": [(-1) ** j * comb(v, j)
                                         for j in range(v + 1)],
                        "deleted_term_constants": deletion_constants})

    t, w = sp.symbols("t w")
    x, y = t * w, t * w ** 2
    # Only the first t-jet is needed.  A(y)=(exp(y)-1)/y.
    r_series = sp.series(
        2 * (1 + x) / (2 + x) * (sp.exp(y) - 1) / y,
        t, 0, 2,
    ).removeO()
    q_series = sp.expand(1 - r_series)
    assert sp.simplify(q_series.coeff(t, 1) + w * (1 + w) / 2) == 0
    return {"maximum": maximum,
            "first_Q_jet": str(q_series),
            "reports": reports}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=12)
    args = parser.parse_args()
    print(audit(args.maximum))
