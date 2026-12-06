"""Isolate the two order-3B syzygies not generated on boundary charts."""

from __future__ import annotations

import importlib.util
from math import comb, gcd, isqrt
from pathlib import Path

from flint import nmod_mat


def load_module(name: str, filename: str):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module



def rational_reconstruct(value: int, modulus: int):
    """Return the canonical small fraction congruent to value modulo modulus."""
    bound = isqrt(modulus // 2)
    old_remainder, remainder = modulus, value % modulus
    old_denominator, denominator = 0, 1
    while remainder > bound:
        quotient = old_remainder // remainder
        old_remainder, remainder = (
            remainder,
            old_remainder - quotient * remainder,
        )
        old_denominator, denominator = (
            denominator,
            old_denominator - quotient * denominator,
        )
    numerator = remainder
    if denominator < 0:
        numerator, denominator = -numerator, -denominator
    if (
        abs(numerator) <= bound
        and denominator <= bound
        and denominator != 0
        and gcd(numerator, denominator) == 1
        and (denominator * value - numerator) % modulus == 0
    ):
        return numerator, denominator
    return None

_ANALYZER = load_module(
    "logproduct_stirling_hilbert", "analyze-logproduct-stirling-hilbert.py"
)
_ANNIHILATOR = load_module(
    "logproduct_boundary_annihilator",
    "check-logproduct-boundary-annihilators.py",
)


def operator_power(operator, power: int, prime: int):
    result = [1]
    for _ in range(power):
        result = _ANNIHILATOR.multiply_polynomials(result, operator, prime)
    return result


def add_coefficient(relation, row_index: int, value: int, prime: int):
    updated = (relation.get(row_index, 0) + value) % prime
    if updated:
        relation[row_index] = updated
    elif row_index in relation:
        del relation[row_index]


def normalized_layer_coefficient(degree: int, shift: int, prime: int):
    value = comb(degree + shift - 1, shift) if shift else 1
    if shift % 2:
        value = -value
    return value % prime


def chart_relation(
    degree: int,
    layer: int,
    base_order: int,
    upper: bool,
    first_operator,
    label_indices,
    prime: int,
):
    power = max(1, layer)
    operator = operator_power(first_operator, power, prime)
    relation = {}
    for derivative_order, operator_value in enumerate(operator):
        if not operator_value:
            continue
        total_order = base_order + derivative_order
        derivative_value = _ANNIHILATOR.derivative_scalar(
            base_order, derivative_order, prime
        )
        for shift in range(min(layer, total_order) + 1):
            order = total_order - shift
            sublayer = layer - shift
            label = _ANNIHILATOR.layer_label(
                degree, order, sublayer, upper
            )
            scalar = (
                operator_value
                * derivative_value
                * normalized_layer_coefficient(degree, shift, prime)
            ) % prime
            add_coefficient(relation, label_indices[label], scalar, prime)
    return relation


def relation_residual(relation, rows, columns: int, prime: int):
    residual = {}
    for row_index, scalar in relation.items():
        _ANNIHILATOR.add_row(residual, rows[row_index], scalar, prime)
    return residual


def matrix_from_columns(columns, row_count: int, prime: int):
    dense = [[0] * len(columns) for _ in range(row_count)]
    for column_index, column in enumerate(columns):
        for row_index, value in column.items():
            dense[row_index][column_index] = value
    return nmod_mat(dense, prime)


def pivot_columns(matrix, rank: int):
    reduced, reduced_rank = matrix.rref()
    assert reduced_rank == rank
    pivots = []
    for row in range(rank):
        for column in range(matrix.ncols()):
            if reduced[row, column]:
                pivots.append(column)
                break
    return pivots


def analyze(degree: int = 3, prime: int = 1_000_003, reconstruct: bool = True):
    block = 2 * degree + 1
    maximum_order = 3 * block
    basis, labels, rows = _ANALYZER.labeled_rows(
        degree, maximum_order + 1, prime
    )
    label_indices = {label: index for index, label in enumerate(labels)}
    first_operator = _ANNIHILATOR.annihilator_coefficients(degree, prime)

    chart_relations = []
    for upper in (False, True):
        for layer in range(4):
            onset = max(1, layer) * block
            for base_order in range(maximum_order - onset + 1):
                relation = chart_relation(
                    degree,
                    layer,
                    base_order,
                    upper,
                    first_operator,
                    label_indices,
                    prime,
                )
                residual = relation_residual(
                    relation, rows, len(basis), prime
                )
                assert not residual, {
                    "upper": upper,
                    "layer": layer,
                    "base_order": base_order,
                    "residual": len(residual),
                }
                chart_relations.append(relation)

    chart_matrix = matrix_from_columns(chart_relations, len(rows), prime)
    chart_rank = chart_matrix.rank()
    assert chart_rank == len(chart_relations)

    source_transpose = [[0] * len(rows) for _ in basis]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            source_transpose[column][row_index] = value
    kernel_matrix, nullity = nmod_mat(source_transpose, prime).nullspace()
    assert nullity == chart_rank + 2, {
        "nullity": nullity,
        "chart_rank": chart_rank,
    }

    combined_columns = list(chart_relations)
    for kernel_column in range(nullity):
        combined_columns.append({
            row: int(kernel_matrix[row, kernel_column])
            for row in range(len(rows))
            if kernel_matrix[row, kernel_column]
        })
    combined = matrix_from_columns(combined_columns, len(rows), prime)
    pivots = pivot_columns(combined, nullity)
    complement_columns = [
        pivot - chart_rank for pivot in pivots if pivot >= chart_rank
    ]
    assert len(complement_columns) == 2, complement_columns

    pivot_rows = pivot_columns(chart_matrix.transpose(), chart_rank)
    square = nmod_mat([
        [chart_matrix[row, column] for column in range(chart_rank)]
        for row in pivot_rows
    ], prime)
    inverse = square.inv()

    representatives = []
    for kernel_column in complement_columns:
        right_hand_side = nmod_mat([
            [kernel_matrix[row, kernel_column]] for row in pivot_rows
        ], prime)
        coefficients = inverse * right_hand_side
        support = []
        for row in range(len(rows)):
            value = int(kernel_matrix[row, kernel_column])
            for column in range(chart_rank):
                value -= int(chart_matrix[row, column]) * int(
                    coefficients[column, 0]
                )
            value %= prime
            if value:
                support.append((labels[row], value))
        leading = support[0][1]
        normalized = []
        for label, value in support:
            value = value * pow(leading, -1, prime) % prime
            if reconstruct:
                reconstructed = rational_reconstruct(value, prime)
                if reconstructed is None:
                    if value > prime // 2:
                        value -= prime
                    display_value = value
                else:
                    numerator, denominator = reconstructed
                    display_value = (
                        numerator
                        if denominator == 1
                        else f"{numerator}/{denominator}"
                    )
            else:
                display_value = value
            normalized.append((label, display_value))
        representatives.append(normalized)

    return {
        "degree": degree,
        "block": block,
        "maximum_order": maximum_order,
        "row_nullity": nullity,
        "boundary_chart_rank": chart_rank,
        "boundary_coupling_dimension": 2,
        "boundary_coupling_support_sizes": [len(item) for item in representatives],
        "boundary_coupling_representatives": representatives,
    }


def crt_pair(first: int, first_prime: int, second: int, second_prime: int):
    multiplier = (
        (second - first) * pow(first_prime, -1, second_prime)
    ) % second_prime
    return (first + first_prime * multiplier) % (first_prime * second_prime)


def analyze_two_primes(first_prime: int = 1_000_003, second_prime: int = 1_000_033):
    first = analyze(prime=first_prime, reconstruct=False)
    second = analyze(prime=second_prime, reconstruct=False)
    first_representatives = first.pop("boundary_coupling_representatives")
    second_representatives = second.pop("boundary_coupling_representatives")
    assert first == second
    modulus = first_prime * second_prime
    combined = []
    for left, right in zip(first_representatives, second_representatives):
        assert [item[0] for item in left] == [item[0] for item in right]
        support = []
        for (label, left_value), (_, right_value) in zip(left, right):
            value = crt_pair(
                left_value, first_prime, right_value, second_prime
            )
            reconstructed = rational_reconstruct(value, modulus)
            if reconstructed is None:
                display_value = value
            else:
                numerator, denominator = reconstructed
                display_value = (
                    numerator
                    if denominator == 1
                    else f"{numerator}/{denominator}"
                )
            support.append((label, display_value))
        combined.append(support)
    first["crt_modulus"] = modulus
    first["boundary_coupling_representatives"] = combined
    return first


def main():
    print(analyze_two_primes(), flush=True)


if __name__ == "__main__":
    main()
