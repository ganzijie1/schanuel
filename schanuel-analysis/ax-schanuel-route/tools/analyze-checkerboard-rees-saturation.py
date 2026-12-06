#!/usr/bin/env python3
"""Compute projective intersections for proper-checkerboard components.

The affine checkerboard is a disjoint union of two Cartesian grids.  After
homogenization the component ideals meet at infinity, so their product is
not saturated.  Eliminating an auxiliary selector computes the saturated
intersection and exposes the missing Rees generators.
"""

from __future__ import annotations

import argparse

import sympy as sp


def root_product(variable, roots, homogenizer):
    value = sp.Integer(1)
    for root in roots:
        value *= variable - root * homogenizer
    return sp.expand(value)


def component_factors(degree: int, parity: int):
    x, y, t = sp.symbols("x y t")
    i_roots = list(range(2, degree + 1))
    j_roots = list(range(degree + 1))
    first_i = [a for a in i_roots if a % 2 == 0]
    second_i = [a for a in i_roots if a % 2 == 1]
    first_j = [a for a in j_roots if a % 2 == parity]
    second_j = [a for a in j_roots if a % 2 != parity]
    return (
        root_product(x, first_i, t),
        root_product(y, first_j, t),
        root_product(x, second_i, t),
        root_product(y, second_j, t),
    )


def saturated_intersection(degree: int, parity: int):
    z, x, y, t = sp.symbols("z x y t")
    a, c, b, d = component_factors(degree, parity)
    generators = [z * a, z * c, (1 - z) * b, (1 - z) * d]
    basis = sp.groebner(generators, z, x, y, t, order="lex")
    eliminated = [sp.Poly(g, x, y, t) for g in basis.polys if not g.as_expr().has(z)]
    return sorted(
        ((p.total_degree(), str(p.LM(order="grevlex")), sp.factor(p.as_expr())) for p in eliminated),
        key=lambda item: (item[0], item[1]),
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[3, 4, 5])
    args = parser.parse_args()
    for degree in args.degrees:
        for parity in (0, 1):
            print(f"L={degree} parity={parity}", flush=True)
            for total_degree, leading, polynomial in saturated_intersection(degree, parity):
                print(f"  degree={total_degree} LM={leading}  {polynomial}", flush=True)


if __name__ == "__main__":
    main()
