#!/usr/bin/env python3
"""Check the uniform closed formula for every odd boundary tail.

For m>=0, put H=3m+4 and r=2m+3.  The lower relation is

  P(D)^r [s^H](1+sz)^(m+1) T(s,z)=0.

This script verifies the sourcewise polynomial-degree bound and constructs
the corresponding actual Hermite row columns.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LAYER = load("check-all-layerwise-chart-chains.py", "odd_tail_layers")
BASE = LAYER.BASE


def odd_tail_parameters(m: int):
    return {
        "m": m,
        "boundary_degree": 2 * m + 1,
        "layer": 3 * m + 4,
        "annihilator_power": 2 * m + 3,
        "chart_power": m + 1,
    }


def odd_tail_relation(degree: int, m: int, q: int):
    parameters = odd_tail_parameters(m)
    block = 2 * degree + 1
    operator = LAYER.polynomial_power(
        BASE.annihilator_coefficients(block),
        parameters["annihilator_power"],
    )
    relation = {}
    for z_shift in range(parameters["chart_power"] + 1):
        scalar = comb(parameters["chart_power"], z_shift)
        layer = parameters["layer"] - z_shift
        for operator_order, coefficient in enumerate(operator):
            if not coefficient:
                continue
            output_order = q + operator_order
            input_order = output_order - z_shift
            if input_order < 0:
                continue
            weight = Fraction(
                scalar * coefficient * factorial(output_order), factorial(q)
            )
            for normalization_shift in range(min(layer, input_order) + 1):
                alpha = (-1) ** normalization_shift * comb(
                    degree + normalization_shift - 1, normalization_shift
                )
                BASE.add_term(
                    relation,
                    (
                        input_order - normalization_shift,
                        parameters["layer"] - degree - output_order,
                    ),
                    weight * alpha,
                )
    return relation


def source_degree_bound(degree: int, m: int):
    parameters = odd_tail_parameters(m)
    layer = parameters["layer"]
    chart_power = parameters["chart_power"]
    maximum_allowed = parameters["annihilator_power"] - 1
    maximum_seen = -1
    surviving_target = False
    block = 2 * degree + 1
    for i in range(degree + 1):
        for j in range(degree + 1):
            boundary = degree + i - j
            exponent = i + j - degree + chart_power
            for first_order in range(block):
                p_values = (0,) if first_order == 0 else range(first_order, layer // 2 + 1)
                for p in p_values:
                    k = layer - boundary - 2 * p
                    if k < 0:
                        continue
                    coefficient = comb(exponent, k) if exponent >= 0 else (
                        (-1) ** k * comb(-exponent + k - 1, k)
                    )
                    if not coefficient:
                        continue
                    z_degree = k + p
                    maximum_seen = max(maximum_seen, z_degree)
                    assert z_degree <= maximum_allowed, (
                        degree,
                        m,
                        i,
                        j,
                        first_order,
                        k,
                        p,
                        z_degree,
                        maximum_allowed,
                    )
                    if (
                        m >= 1
                        and boundary == parameters["boundary_degree"]
                        and exponent == -m
                        and p == 0
                        and k == m + 3
                    ):
                        surviving_target = True
    assert maximum_seen == maximum_allowed
    if m >= 1 and degree >= parameters["boundary_degree"]:
        assert surviving_target
    return maximum_seen, maximum_allowed, surviving_target


if __name__ == "__main__":
    for m in range(6):
        minimum_degree = max(2 * m + 1, 1)
        for L in (minimum_degree, minimum_degree + 2):
            print(
                odd_tail_parameters(m)
                | {"L": L, "degree_check": source_degree_bound(L, m)}
            )

    # The first two specializations agree literally with the previously
    # verified b=1 and b=3 formulas.
    COUPLING = load("check-multilayer-coupling-chains.py", "odd_tail_coupling")
    SECOND = load("check-second-odd-tail.py", "second_odd_tail")
    for L in (3, 4, 5):
        assert odd_tail_relation(L, 0, 0) == COUPLING.coupling_relation(L, 3, 0)
        assert odd_tail_relation(L, 1, 0) == SECOND.second_odd_tail_relation(L, 0)

    # Reflection supplies the independent upper-chart copy.
    for m in range(4):
        L = max(2 * m + 1, 1)
        lower = odd_tail_relation(L, m, 0)
        upper = BASE.reflect(lower)
        assert lower and upper and lower != upper
    print("PASS: uniform closed odd-tail formula verified sourcewise for m=0..5")
