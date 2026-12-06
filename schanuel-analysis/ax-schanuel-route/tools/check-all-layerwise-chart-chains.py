#!/usr/bin/env python3
"""Verify every layerwise identity P(D)^h T_h in actual Hermite rows.

This converts the normalized chart coefficient

    T=(1+sz)^(-L) H = sum_h s^h T_h

into the original centered row labels and checks the resulting finite
relations over Q.  It covers the baseline lower/upper chain in every
boundary block; the additional odd-tail coupling generators are separate.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent
BASE_PATH = HERE / "check-first-chart-chain-map.py"
SPEC = importlib.util.spec_from_file_location("first_chart", BASE_PATH)
assert SPEC is not None and SPEC.loader is not None
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)


def multiply(left: list[int], right: list[int]) -> list[int]:
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] += a * b
    return product


def polynomial_power(polynomial: list[int], exponent: int) -> list[int]:
    result = [1]
    for _ in range(exponent):
        result = multiply(result, polynomial)
    return result


def layer_relation(degree: int, layer: int, q: int):
    """Actual lower-chart rows for P^max(1,h) T_h at shift q."""
    block = 2 * degree + 1
    annihilator = BASE.annihilator_coefficients(block)
    operator = polynomial_power(annihilator, max(1, layer))
    relation: dict[tuple[int, int], Fraction] = {}
    for m, coefficient in enumerate(operator):
        if not coefficient:
            continue
        r = q + m
        derivative_weight = Fraction(coefficient * factorial(r), factorial(q))
        # (1+sz)^(-L)=sum_k (-1)^k binom(L+k-1,k)s^k z^k.
        # In [z^r]T_h, the H_(h-k) term has radial order r-k.
        # Its angular exponent (h-k)-L-(r-k)=h-L-r is independent of k.
        for k in range(min(layer, r) + 1):
            unit_coefficient = (-1) ** k * comb(degree + k - 1, k)
            BASE.add_term(
                relation,
                (r - k, layer - degree - r),
                derivative_weight * unit_coefficient,
            )
    return relation


def check_case(degree: int, max_layer: int, shifts: int = 3):
    block = 2 * degree + 1
    max_order = shifts - 1 + max(1, max_layer) * block
    basis, labels, rows = BASE.exact_labeled_rows(degree, max_order + 1)
    verified = 0
    for layer in range(max_layer + 1):
        for q in range(shifts):
            lower = layer_relation(degree, layer, q)
            upper = BASE.reflect(lower)
            for relation in (lower, upper):
                residue = BASE.evaluate_relation(relation, rows, len(basis))
                assert not any(residue), (degree, layer, q, relation, residue)
                verified += 1
    return {
        "L": degree,
        "B": block,
        "layers": max_layer + 1,
        "shifts_per_layer": shifts,
        "verified_relations": verified,
        "max_radial_order": max_order,
    }


if __name__ == "__main__":
    for L, max_h in ((1, 6), (2, 5), (3, 4)):
        print(check_case(L, max_h))
    print("PASS over Q: all tested P(D)^h T_h lower/upper chains are actual Hermite relations")
