#!/usr/bin/env python3
"""Verify the four first-block boundary recurrence chains over Q.

The centered Hermite row ``ell_(r,n)`` extracts the coefficient of
``w^r s^n``.  In the lower blow-up

    H_-(s,z) = s^L F(sz,s) = sum_h s^h H_h(z),

the coefficient ``H_h[z^r]`` is therefore the actual row
``ell_(r,h-L-r)``.  This script inserts that label conversion into

    D_B H_0 = 0,
    D_B (H_1 - L z H_0) = 0,

and verifies the resulting relations against the exact rational centered
Stirling matrix.  Reflection ``n -> -n`` gives the two upper-chart chains.
No modular arithmetic or numerical tolerance is used.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent
ANALYZER_PATH = HERE / "analyze-logproduct-stirling-hilbert.py"
SPEC = importlib.util.spec_from_file_location("centered_analyzer", ANALYZER_PATH)
assert SPEC is not None and SPEC.loader is not None
ANALYZER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ANALYZER)


def stirling_second(size: int) -> list[list[int]]:
    values = [[0] * size for _ in range(size)]
    values[0][0] = 1
    for n in range(1, size):
        for k in range(1, n + 1):
            values[n][k] = values[n - 1][k - 1] + k * values[n - 1][k]
    return values


def exact_labeled_rows(degree: int, jets: int, a_value: int = 1):
    """Rebuild ``labeled_rows`` over Q and retain its row labels."""
    basis = ANALYZER._CENTERED.centered_basis(degree)
    stirling = stirling_second(jets)
    sparse: dict[tuple[int, int], dict[int, Fraction]] = {}
    for column, (i, j, first_order, second_order) in enumerate(basis):
        additive_degree = i + j
        for order in range(jets):
            for first_power in range(first_order, order + 1):
                first_value = Fraction(
                    factorial(first_order) * stirling[first_power][first_order],
                    factorial(first_power),
                )
                if not first_value:
                    continue
                for second_power in range(
                    second_order, order - first_power + 1
                ):
                    polynomial_power = order - first_power - second_power
                    if polynomial_power > additive_degree:
                        continue
                    second_value = Fraction(
                        factorial(second_order)
                        * stirling[second_power][second_order],
                        factorial(second_power),
                    )
                    exponent = i - j + first_power - second_power
                    value = (
                        comb(additive_degree, polynomial_power)
                        * first_value
                        * second_value
                        * a_value ** (j + second_power)
                    )
                    if value:
                        row = sparse.setdefault((order, exponent), {})
                        row[column] = row.get(column, Fraction()) + value
    labels = sorted(label for label, row in sparse.items() if row)
    rows = {label: sparse[label] for label in labels}
    return basis, labels, rows


def annihilator_coefficients(block: int, a_value: int = 1) -> list[int]:
    """Coefficients d_m of prod_{v=0}^{B-1} (X-a v)."""
    coefficients = [1]
    for index in range(block):
        root = a_value * index
        new = [0] * (len(coefficients) + 1)
        for power, value in enumerate(coefficients):
            new[power] -= root * value
            new[power + 1] += value
        coefficients = new
    return coefficients


def add_term(relation, label, coefficient):
    if coefficient:
        relation[label] = relation.get(label, Fraction()) + Fraction(coefficient)
        if not relation[label]:
            del relation[label]


def lower_relations(degree: int, q: int, coefficients: list[int]):
    """Return the h=0 and corrected h=1 lower-chart relations."""
    h0: dict[tuple[int, int], Fraction] = {}
    h1: dict[tuple[int, int], Fraction] = {}
    for m, d_m in enumerate(coefficients):
        if not d_m:
            continue
        r = q + m
        weight = Fraction(d_m * factorial(r), factorial(q))
        # H_0[z^r] = ell_(r,-L-r).
        add_term(h0, (r, -degree - r), weight)
        # H_1[z^r] - L H_0[z^(r-1)].
        add_term(h1, (r, 1 - degree - r), weight)
        if r >= 1:
            add_term(h1, (r - 1, 1 - degree - r), -degree * weight)
    return h0, h1


def reflect(relation, a_value: int = 1):
    """Apply s -> a/s: ell_(r,n) -> a^(-n) ell_(r,-n)."""
    reflected = {}
    for (r, n), value in relation.items():
        scale = Fraction(a_value ** (-n), 1) if n <= 0 else Fraction(1, a_value**n)
        reflected[(r, -n)] = value * scale
    return reflected


def evaluate_relation(relation, rows, columns: int) -> list[Fraction]:
    result = [Fraction()] * columns
    for label, scalar in relation.items():
        assert label in rows, f"missing actual Hermite row {label}"
        for column, value in rows[label].items():
            result[column] += scalar * value
    return result


def relation_rank(relations, labels):
    label_index = {label: index for index, label in enumerate(labels)}
    matrix = fmpq_mat(len(relations), len(labels))
    for row, relation in enumerate(relations):
        for label, value in relation.items():
            matrix[row, label_index[label]] = fmpq(value.numerator, value.denominator)
    return matrix.rank()


def check_degree(degree: int, a_value: int = 1):
    block = 2 * degree + 1
    q_values = list(range(block + 1))
    max_order = max(q_values) + block
    basis, labels, rows = exact_labeled_rows(degree, max_order + 1, a_value)
    coefficients = annihilator_coefficients(block, a_value)
    all_relations = []
    for q in q_values:
        lower0, lower1 = lower_relations(degree, q, coefficients)
        quartet = [
            lower0,
            lower1,
            reflect(lower0, a_value),
            reflect(lower1, a_value),
        ]
        for relation in quartet:
            residue = evaluate_relation(relation, rows, len(basis))
            assert not any(residue), (degree, q, relation, residue)
        all_relations.extend(quartet)
    rank = relation_rank(all_relations, labels)
    assert rank == len(all_relations), (degree, rank, len(all_relations))
    return {
        "L": degree,
        "a": a_value,
        "B": block,
        "q_count": len(q_values),
        "verified_relations": len(all_relations),
        "relation_rank": rank,
        "first_lower_h0": lower_relations(degree, 0, coefficients)[0],
    }


if __name__ == "__main__":
    for L in (1, 2, 3, 4):
        print(check_degree(L))
    for L in (1, 2, 3):
        print(check_degree(L, a_value=2))
    print("PASS over Q: all four first-block chart chains are actual independent Hermite row relations")
