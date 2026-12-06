#!/usr/bin/env python3
"""Check the exact syzygy linking layer and coupling recurrence columns.

For A_h=P^h T_h and C_h=P^h(T_(h+1)+zT_h),

    A_(h+1) = P C_h - (zP+(h+1)P') A_h.

The script verifies this coefficientwise in the actual Hermite row basis.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent
COUPLING_PATH = HERE / "check-multilayer-coupling-chains.py"
SPEC = importlib.util.spec_from_file_location("coupling_syzygy_base", COUPLING_PATH)
assert SPEC is not None and SPEC.loader is not None
COUPLING = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COUPLING)
LAYER = COUPLING.LAYER
BASE = COUPLING.BASE


def add_scaled(target, source, scalar):
    for label, value in source.items():
        BASE.add_term(target, label, scalar * value)


def apply_constant_operator(family, coefficients, q: int):
    result = {}
    for m, coefficient in enumerate(coefficients):
        if coefficient:
            weight = Fraction(coefficient * factorial(q + m), factorial(q))
            add_scaled(result, family(q + m), weight)
    return result


def apply_z_constant_operator(family, coefficients, q: int):
    if q == 0:
        return {}
    return apply_constant_operator(family, coefficients, q - 1)


def check_syzygy(degree: int, h: int, q: int):
    assert h >= 3
    block = 2 * degree + 1
    p = BASE.annihilator_coefficients(block)
    p_prime = [(m + 1) * p[m + 1] for m in range(len(p) - 1)]

    a_h = lambda shift: LAYER.layer_relation(degree, h, shift)
    c_h = lambda shift: COUPLING.coupling_relation(degree, h, shift)

    right = apply_constant_operator(c_h, p, q)
    add_scaled(right, apply_z_constant_operator(a_h, p, q), -1)
    add_scaled(right, apply_constant_operator(a_h, p_prime, q), -(h + 1))
    left = LAYER.layer_relation(degree, h + 1, q)
    assert right == left, (degree, h, q, left, right)


if __name__ == "__main__":
    checked = 0
    for L in (1, 2, 3, 4):
        for h in range(3, 7):
            for q in range(4):
                check_syzygy(L, h, q)
                checked += 1
    print(
        f"PASS: {checked} exact row syzygies "
        "A_(h+1)=P C_h-(zP+(h+1)P')A_h"
    )
