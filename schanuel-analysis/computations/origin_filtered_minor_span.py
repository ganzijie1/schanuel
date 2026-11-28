"""Minor spans after imposing exact Waldschmidt origin jets."""

from __future__ import annotations

from itertools import combinations
from math import comb, factorial

import numpy as np
import sympy as sp

from adjacent_ideal_modular_a2_scan import MODULUS, exponent_vectors
from growing_node_p_only_span import determinant_vector


def origin_kernel(additive_degree: int, spectral_degree: int, order: int):
    monomials = [
        (i, j)
        for j in range(spectral_degree + 1)
        for i in range(additive_degree + 1)
    ]
    constraints = sp.Matrix(
        [
            [
                (
                    factorial(k)
                    // factorial(k - i)
                    * j ** (k - i)
                    if i <= k
                    else 0
                )
                for i, j in monomials
            ]
            for k in range(order)
        ]
    )
    basis = constraints.nullspace()
    integral = []
    for vector in basis:
        denominator = sp.ilcm(*(int(sp.denom(value)) for value in vector))
        integral.append([int(value * denominator) for value in vector])
    return monomials, np.array(integral, dtype=np.int64).T


def filtered_pieces(
    additive_degree: int,
    spectral_degree: int,
    origin_order: int,
    nodes: list[tuple[int, int]],
    jet_count: int,
    modulus: int,
    coefficient_basis: np.ndarray | None = None,
):
    monomials, default_kernel = origin_kernel(
        additive_degree, spectral_degree, origin_order
    )
    kernel = default_kernel if coefficient_basis is None else coefficient_basis
    variable_count = kernel.shape[1]
    row_count = 2 * (additive_degree + 1)
    width = len(nodes) * jet_count * 2
    pieces = np.zeros((row_count, width, variable_count), dtype=np.int64)
    v = sp.symbols("V")
    curve = v**2 - 1
    for node, (m_value, t_value) in enumerate(nodes):
        z_value = m_value * curve + t_value * v
        w_value = (2**m_value) * (3**t_value)
        for jet in range(jet_count):
            for epsilon in range(2):
                column = (node * jet_count + jet) * 2 + epsilon
                for variable in range(variable_count):
                    expression = 0
                    for monomial, coefficient in zip(monomials, kernel[:, variable]):
                        if coefficient == 0:
                            continue
                        i, j = monomial
                        for lowering in range(min(jet, i) + 1):
                            scalar = (
                                comb(jet, lowering)
                                * factorial(i)
                                // factorial(i - lowering)
                                * j ** (jet - lowering)
                                * w_value**j
                            )
                            expression += (
                                int(coefficient)
                                * scalar
                                * z_value ** (i - lowering)
                                * v**epsilon
                            )
                    polynomial = sp.Poly(sp.expand(expression), v)
                    for (degree,), coefficient in polynomial.terms():
                        if degree < row_count:
                            pieces[degree, column, variable] = int(coefficient) % modulus
    return pieces, kernel


def span_rank(
    additive_degree: int,
    spectral_degree: int,
    origin_order: int,
    nodes: list[tuple[int, int]],
    jet_count: int,
    modulus: int = MODULUS,
    max_deterministic: int | None = None,
    random_checks: int = 0,
):
    linear, kernel = filtered_pieces(
        additive_degree,
        spectral_degree,
        origin_order,
        nodes,
        jet_count,
        modulus,
    )
    row_count, width, variable_count = linear.shape
    levels = [exponent_vectors(variable_count, degree) for degree in range(row_count + 1)]
    indices = [{value: index for index, value in enumerate(level)} for level in levels]
    max_states = max(map(len, levels))
    transitions = np.zeros((row_count, max_states, variable_count), dtype=np.int64)
    for degree in range(row_count):
        for state, exponents in enumerate(levels[degree]):
            for variable in range(variable_count):
                target = list(exponents)
                target[variable] += 1
                transitions[degree, state, variable] = indices[degree + 1][tuple(target)]
    level_sizes = np.array(list(map(len, levels)), dtype=np.int64)
    allowed = np.arange(len(levels[row_count]), dtype=np.int64)
    pivots: dict[int, np.ndarray] = {}

    def add(vector: np.ndarray):
        vector = vector.copy() % modulus
        for pivot, basis in pivots.items():
            if vector[pivot]:
                vector = (vector - int(vector[pivot]) * basis) % modulus
        support = np.flatnonzero(vector)
        if len(support) == 0:
            return
        pivot = int(support[0])
        vector = vector * pow(int(vector[pivot]), -1, modulus) % modulus
        pivots[pivot] = vector

    checked = 0
    for checked, columns in enumerate(combinations(range(width), row_count), start=1):
        vector = determinant_vector(
            linear,
            np.array(columns, dtype=np.int64),
            transitions,
            level_sizes,
            allowed,
            modulus,
        )
        add(vector)
        if len(pivots) == len(allowed):
            break
        if max_deterministic is not None and checked >= max_deterministic:
            break
    rng = np.random.default_rng(20261125)
    for _ in range(random_checks):
        columns = tuple(sorted(map(int, rng.choice(width, row_count, replace=False))))
        checked += 1
        vector = determinant_vector(
            linear,
            np.array(columns, dtype=np.int64),
            transitions,
            level_sizes,
            allowed,
            modulus,
        )
        add(vector)
        if len(pivots) == len(allowed):
            break
    result = {
        "A": additive_degree,
        "B": spectral_degree,
        "origin_order": origin_order,
        "kernel_dimension": kernel.shape[1],
        "nodes": nodes,
        "jet_count": jet_count,
        "target_symmetric_power": len(allowed),
        "minor_span_rank": len(pivots),
        "checked": checked,
    }
    missing = [
        levels[row_count][index]
        for index in range(len(allowed))
        if index not in pivots
    ]
    if len(missing) <= 100:
        result["missing_monomials"] = missing
    print(result, flush=True)
    return result


if __name__ == "__main__":
    cases = [
        [(0, 1)],
        [(0, 1), (0, 2)],
        [(0, 1), (1, 1)],
        [(0, 1), (1, 1), (0, 2), (1, 2)],
    ]
    for case in cases:
        span_rank(1, 2, 2, case, jet_count=4)
