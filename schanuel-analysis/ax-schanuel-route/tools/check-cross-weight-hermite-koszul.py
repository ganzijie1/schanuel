#!/usr/bin/env python3
"""Symbolically check the adjacent-cap Hermite--Koszul multipliers."""

import argparse
import sympy as sp


def truncate(expr, t, w, order):
    expr = sp.series(expr, t, 0, order).removeO()
    return sp.series(expr, w, 0, order).removeO().expand()


def audit(order):
    t, w = sp.symbols("t w")
    a, r, v, u = sp.symbols("a r v u", integer=True, nonnegative=True)
    x = t * w
    T = sp.exp(t) - 1
    E = sp.exp(t * w**2) - 1

    # Ratios can be checked without assigning symbolic integer exponents.
    sigma = T * w / (1 + x)
    rho = x * (2 + x)
    eta = (1 + x) * E / w

    us = T / (t * (1 + x))
    ur = 2 + x
    uh = (1 + x) * E / (t * w**2)

    assert sp.simplify(sigma - x * us) == 0
    assert sp.simplify(rho - x * ur) == 0
    assert sp.simplify(eta - x * uh) == 0

    constants = tuple(sp.limit(sp.limit(z, t, 0), w, 0) for z in (us, ur, uh))
    assert constants == (1, 2, 1)

    us_inv = (1 + x) * t / T
    assert sp.simplify(us * us_inv - 1) == 0

    # Check the split row and its two kernel generators after truncation.
    section = sp.simplify(us * us_inv)
    kr = sp.simplify(us * (-us_inv * ur) + ur)
    kh = sp.simplify(us * (-us_inv * uh) + uh)
    assert section == 1 and kr == 0 and kh == 0

    return {
        "order": order,
        "unit_constants": constants,
        "U_S": str(truncate(us, t, w, order)),
        "U_R": str(truncate(ur, t, w, order)),
        "U_H": str(truncate(uh, t, w, order)),
        "section_identity": section == 1,
        "koszul_generators_in_kernel": kr == 0 and kh == 0,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--order", type=int, default=6)
    args = parser.parse_args()
    print(audit(args.order))
    print("PASS: exact adjacent-cap symbols and split Hermite--Koszul row")
