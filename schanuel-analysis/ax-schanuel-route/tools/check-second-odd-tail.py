#!/usr/bin/env python3
"""Verify the explicit b=3 odd-tail relation beginning in block five.

The lower relation is

    P(D)^5 (T_7 + 2 z T_6 + z^2 T_5)=0,

with its coefficient shifts and upper reflection.  The script checks the
sourcewise degree bound and verifies that these two chains fill exactly the
known fifth-block quotient for L=5.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


MINIMAL = load("check-minimal-42-chart-generators.py", "tail_generators")
LAYER = MINIMAL.LAYER
BASE = MINIMAL.BASE


def second_odd_tail_relation(degree: int, q: int):
    """Rows for [z^q] P^5(T_7+2zT_6+z^2T_5)."""
    block = 2 * degree + 1
    operator = LAYER.polynomial_power(BASE.annihilator_coefficients(block), 5)
    relation = {}
    for z_shift, scalar in enumerate((1, 2, 1)):
        layer = 7 - z_shift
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
                alpha = (-1) ** k * comb(degree + k - 1, k)
                BASE.add_term(
                    relation,
                    (input_order - k, layer - degree - input_order),
                    weight * alpha,
                )
    return relation


def source_degree_bound(degree: int):
    """Check that [s^7](1+sz)^2 T has z-degree at most four."""
    maximum_degree = -1
    witnesses = []
    block = 2 * degree + 1
    for i in range(degree + 1):
        for j in range(degree + 1):
            boundary = degree + i - j
            exponent = i + j - degree + 2
            for first_order in range(block):
                # (exp(s^2 z)-1)^U has only powers p>=U, with the U=0
                # factor equal to one (so only p=0 occurs).
                p_values = (0,) if first_order == 0 else range(first_order, 4)
                for p in p_values:
                    k = 7 - boundary - 2 * p
                    if k < 0:
                        continue
                    if exponent >= 0 and k > exponent:
                        continue
                    polynomial_degree = k + p
                    maximum_degree = max(maximum_degree, polynomial_degree)
                    if polynomial_degree == 4:
                        witnesses.append((i, j, first_order, k, p))
                    assert polynomial_degree <= 4, (
                        degree,
                        i,
                        j,
                        first_order,
                        k,
                        p,
                        polynomial_degree,
                    )
    assert maximum_degree == 4
    return maximum_degree, len(witnesses)


def column_rank(columns, prime: int = 1_000_003):
    labels = sorted(set().union(*(set(column) for column in columns)))
    index = {label: row for row, label in enumerate(labels)}
    matrix = nmod_mat(len(labels), len(columns), prime)
    for column_index, column in enumerate(columns):
        for label, value in column.items():
            matrix[index[label], column_index] = (
                value.numerator % prime
                * pow(value.denominator % prime, -1, prime)
                % prime
            )
    return matrix.rank()


def fifth_block_rank(cutoff: int):
    degree = 5
    block = 11
    assert cutoff > 5 * block
    old_columns, _ = MINIMAL.candidates(degree, cutoff, coupling_policy="all")
    tail_columns = []
    for q in range(cutoff - 5 * block):
        lower = second_odd_tail_relation(degree, q)
        tail_columns.extend((lower, BASE.reflect(lower)))
    old_rank = column_rank(old_columns)
    augmented_rank = column_rank(old_columns + tail_columns)
    assert augmented_rank - old_rank == len(tail_columns)
    return {
        "L": degree,
        "T": cutoff,
        "old_chart_rank": old_rank,
        "new_tail_columns": len(tail_columns),
        "augmented_rank": augmented_rank,
    }


if __name__ == "__main__":
    for L in (3, 4, 5, 6):
        print({"L": L, "degree_bound": source_degree_bound(L)})
    # T=56 is the first order containing block five.  Note 58 independently
    # computes the complete left nullity there as 368.
    first = fifth_block_rank(56)
    assert first == {
        "L": 5,
        "T": 56,
        "old_chart_rank": 366,
        "new_tail_columns": 2,
        "augmented_rank": 368,
    }
    print(first)
    # The same two recurrence chains supply all eighteen missing directions
    # at the larger unsaturated cutoff T=64 (full nullity 496).
    later = fifth_block_rank(64)
    assert later == {
        "L": 5,
        "T": 64,
        "old_chart_rank": 478,
        "new_tail_columns": 18,
        "augmented_rank": 496,
    }
    print(later)
    print("PASS: explicit b=3 odd-tail chains close the fifth-block deficit")
