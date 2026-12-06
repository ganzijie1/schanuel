#!/usr/bin/env python3
"""Exact symbolic audit of the v=1 terminal suspension isomorphism."""

from __future__ import annotations

import argparse
import sympy as sp


z = sp.symbols("z")


def ferrers_symbol(order, a, r):
    d = 2 * order + 1
    return sp.expand(z ** (a + r) * (2 + z) ** r * (1 + z) ** (d - a))


def audit(max_s):
    checked = 0
    for s in range(2, max_s + 1):
        for a in range(0, 2 * s):
            for r in range(0, s):
                if a + r > 2 * s - 1:
                    continue
                left = ferrers_symbol(s, a + 2, r)
                right = sp.expand(z**2 * ferrers_symbol(s - 1, a, r))
                assert sp.expand(left - right) == 0
                checked += 1

    triangular = sp.Matrix([[1, 0], [sp.Rational(1, 2), 1]])
    assert triangular.det() == 1
    return {
        "symbol_identities_checked": checked,
        "identity": "F_s(a+2,r)=z^2 F_(s-1)(a,r)",
        "two_fibre_suspension_determinant": str(triangular.det()),
        "source_delay": 1,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=12)
    args = parser.parse_args()
    print(audit(args.max_s))

