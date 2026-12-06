#!/usr/bin/env python3
"""Verify every elementary Ferrers/Pascal edge as an actual Hermite syzygy."""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from functools import cache
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LAYER = load("check-all-layerwise-chart-chains.py", "ferrers_edge_layers")
BASE = LAYER.BASE


def ferrers_degree(c: int, H: int):
    return min(H, max(H - c - 1, (H + c) // 2))


def relation_power(c: int, H: int):
    return ferrers_degree(c, H) + 1


@cache
def annihilator(L: int):
    return tuple(BASE.annihilator_coefficients(2 * L + 1))


@cache
def operator_power(L: int, exponent: int):
    return tuple(LAYER.polynomial_power(list(annihilator(L)), exponent))


@cache
def ferrers_relation(L: int, c: int, H: int, q: int):
    """Rows for P^(mu+1)[s^H](1+sz)^c T at shift q."""
    B = 2 * L + 1
    operator = operator_power(L, relation_power(c, H))
    relation = {}
    for z_shift in range(min(c, H) + 1):
        scalar = comb(c, z_shift)
        layer = H - z_shift
        for m, coefficient in enumerate(operator):
            if not coefficient:
                continue
            output_order = q + m
            input_order = output_order - z_shift
            if input_order < 0:
                continue
            weight = Fraction(
                scalar * coefficient * factorial(output_order), factorial(q)
            )
            for k in range(min(layer, input_order) + 1):
                alpha = (-1) ** k * comb(L + k - 1, k)
                BASE.add_term(
                    relation,
                    (input_order - k, H - L - output_order),
                    weight * alpha,
                )
    return relation


def add_scaled(target, source, scalar):
    for label, value in source.items():
        BASE.add_term(target, label, scalar * value)


def apply_operator(family, coefficients, q: int):
    result = {}
    for m, coefficient in enumerate(coefficients):
        if coefficient:
            add_scaled(
                result,
                family(q + m),
                Fraction(coefficient * factorial(q + m), factorial(q)),
            )
    return result


def check_edge(L: int, c: int, H: int, q: int):
    assert H >= 1 and c + 1 < L
    B = 2 * L + 1
    P = list(annihilator(L))
    P_prime = [(j + 1) * P[j + 1] for j in range(B)]
    r_new = relation_power(c + 1, H)
    r_left = relation_power(c, H)
    r_down = relation_power(c, H - 1)
    R = max(r_new, r_left, r_down + 1)

    new = lambda shift: ferrers_relation(L, c + 1, H, shift)
    left = lambda shift: ferrers_relation(L, c, H, shift)
    down = lambda shift: ferrers_relation(L, c, H - 1, shift)

    result = apply_operator(new, operator_power(L, R - r_new), q)
    add_scaled(
        result,
        apply_operator(left, operator_power(L, R - r_left), q),
        -1,
    )
    if q > 0:
        add_scaled(
            result,
            apply_operator(down, operator_power(L, R - r_down), q - 1),
            -1,
        )
    derivative_operator = LAYER.multiply(
        P_prime, operator_power(L, R - 1 - r_down)
    )
    add_scaled(result, apply_operator(down, derivative_operator, q), -R)
    assert not result, (L, c, H, q, r_new, r_left, r_down, R, result)
    return r_new, r_left, r_down, R


if __name__ == "__main__":
    checked = 0
    samples = []
    for L in range(3, 6):
        for c in range(L - 1):
            for H in range(1, min(3 * L, 11) + 1):
                for q in range(2):
                    data = check_edge(L, c, H, q)
                    checked += 1
                    if H == 3 * (c + 1) + 1:
                        samples.append((L, c, H, data))
    print({"checked_edges": checked, "corner_samples": samples[:12]})
    print("PASS: all tested Ferrers/Pascal Weyl edge syzygies vanish exactly")
