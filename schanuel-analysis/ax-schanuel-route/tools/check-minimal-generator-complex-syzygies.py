#!/usr/bin/env python3
"""Exact first syzygies in the minimal 4,2 boundary generator complex."""

import importlib.util
from fractions import Fraction
from math import factorial
from pathlib import Path
import sympy as sp


HERE = Path(__file__).resolve().parent


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LAYER = load("check-all-layerwise-chart-chains.py", "layerwise")
COUPLING = load("check-multilayer-coupling-chains.py", "coupling")
BASE = LAYER.BASE


def add_scaled(target, source, scalar):
    for label, value in source.items():
        value = target.get(label, Fraction(0)) + scalar * value
        if value:
            target[label] = value
        elif label in target:
            del target[label]


def operator_syzygy(L, h, upper=False):
    """P C_h-B_(h+1)-(h+1) P' B_h=0 for C_h=P^h(T_(h+1)+zT_h)."""
    B = 2 * L + 1
    p = BASE.annihilator_coefficients(B)
    derivative = [(j + 1) * p[j + 1] for j in range(B)]
    result = {}
    terms = []
    for q, coefficient in enumerate(p):
        if coefficient:
            relation = COUPLING.coupling_relation(L, h, q)
            if upper:
                relation = BASE.reflect(relation)
            scalar = Fraction(coefficient * factorial(q))
            add_scaled(result, relation, scalar)
            terms.append((f"C_{h}({q})", scalar))
    relation = LAYER.layer_relation(L, h + 1, 0)
    if upper:
        relation = BASE.reflect(relation)
    add_scaled(result, relation, -1)
    terms.append((f"B_{h+1}(0)", Fraction(-1)))
    for q, coefficient in enumerate(derivative):
        if coefficient:
            relation = LAYER.layer_relation(L, h, q)
            if upper:
                relation = BASE.reflect(relation)
            scalar = Fraction(-(h + 1) * coefficient * factorial(q))
            add_scaled(result, relation, scalar)
            terms.append((f"B_{h}({q})", scalar))
    assert not result, (L, h, upper, result)
    return terms


def primitive_normalized(terms, B):
    scale = factorial(B)
    return [(name, value / scale) for name, value in terms if value]


def even_coupling_independence(L, prime=1_000_003):
    """C_4(0) is not in the naive span before adjoining a grid differential."""
    B = 2 * L + 1
    maximum = 4 * B
    columns = []
    for h in range(5):
        onset = max(1, h) * B
        for q in range(maximum - onset + 1):
            columns.append(LAYER.layer_relation(L, h, q))
    for q in range(B + 1):
        columns.append(COUPLING.coupling_relation(L, 3, q))
    target = COUPLING.coupling_relation(L, 4, 0)
    labels = sorted(set(target).union(*(set(column) for column in columns)))
    index = {label: i for i, label in enumerate(labels)}
    from flint import nmod_mat
    matrix = nmod_mat(len(labels), len(columns), prime)
    augmented = nmod_mat(len(labels), len(columns) + 1, prime)
    for column_index, column in enumerate(columns + [target]):
        for label, value in column.items():
            value = value.numerator * pow(value.denominator, -1, prime) % prime
            augmented[index[label], column_index] = value
            if column_index < len(columns):
                matrix[index[label], column_index] = value
    rank = matrix.rank()
    augmented_rank = augmented.rank()
    assert augmented_rank == rank + 1
    return len(labels), len(columns), rank, augmented_rank


for L in (2, 3):
    B = 2 * L + 1
    for h in (3, 4):
        lower = operator_syzygy(L, h, False)
        upper = operator_syzygy(L, h, True)
        assert lower == upper
        print(f"L={L} h={h} normalized_syzygy={primitive_normalized(lower, B)}")
    print("  naive_even_coupling_ranks=", even_coupling_independence(L))

# The two frequency directions meet through the standard grid Koszul map.
Pu, Pv = sp.symbols("P_u P_v")
d1 = sp.Matrix([[Pu, Pv]])
d2 = sp.Matrix([[-Pv], [Pu]])
assert d1 * d2 == sp.zeros(1, 1)
print("grid_vertex_d1=", d1, "grid_vertex_d2=", d2)
print("PASS: exact generator syzygies and vertex Koszul sign verified.")
