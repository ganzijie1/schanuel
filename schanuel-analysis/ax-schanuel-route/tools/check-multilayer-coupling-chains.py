#!/usr/bin/env python3
"""Verify P(D)^h(T_(h+1)+z T_h)=0 in actual Hermite rows."""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent
LAYER_PATH = HERE / "check-all-layerwise-chart-chains.py"
SPEC = importlib.util.spec_from_file_location("layer_chains", LAYER_PATH)
assert SPEC is not None and SPEC.loader is not None
LAYER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LAYER)
BASE = LAYER.BASE


def coupling_relation(degree: int, coupling_layer: int, q: int):
    """Rows for P^h(T_(h+1)+zT_h), where h>=3."""
    assert coupling_layer >= 3
    block = 2 * degree + 1
    annihilator = BASE.annihilator_coefficients(block)
    operator = LAYER.polynomial_power(annihilator, coupling_layer)
    relation: dict[tuple[int, int], Fraction] = {}
    for m, coefficient in enumerate(operator):
        if not coefficient:
            continue
        r = q + m
        derivative_weight = Fraction(coefficient * factorial(r), factorial(q))
        # If alpha_k=(-1)^k binom(L+k-1,k) are the coefficients of
        # (1+sz)^(-L), then T_(h+1)+zT_h has coefficient
        # beta_0=1 and beta_k=alpha_k+alpha_(k-1)
        #       =(-1)^k binom(L+k-2,k).
        for k in range(min(coupling_layer + 1, r) + 1):
            beta = 1 if k == 0 else (-1) ** k * comb(degree + k - 2, k)
            BASE.add_term(
                relation,
                (r - k, coupling_layer + 1 - degree - r),
                derivative_weight * beta,
            )
    return relation


def check_case(degree: int, max_h: int, shifts: int = 3):
    block = 2 * degree + 1
    max_order = shifts - 1 + max_h * block
    basis, _labels, rows = BASE.exact_labeled_rows(degree, max_order + 1)
    verified = 0
    for h in range(3, max_h + 1):
        for q in range(shifts):
            lower = coupling_relation(degree, h, q)
            upper = BASE.reflect(lower)
            for relation in (lower, upper):
                residue = BASE.evaluate_relation(relation, rows, len(basis))
                assert not any(residue), (degree, h, q, relation, residue)
                verified += 1
    return {
        "L": degree,
        "B": block,
        "coupling_layers": list(range(3, max_h + 1)),
        "shifts_per_layer": shifts,
        "verified_relations": verified,
    }


if __name__ == "__main__":
    for L, max_h in ((1, 6), (2, 5), (3, 4)):
        print(check_case(L, max_h))
    print("PASS over Q: all tested multilayer coupling chains are actual Hermite relations")
