"""Isolate the predicted b=3 boundary couplings at radial block five."""

from __future__ import annotations

import importlib.util
from collections import Counter
from pathlib import Path

from flint import nmod_mat


def load_module(name: str, filename: str):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_ANALYZER = load_module(
    "logproduct_stirling_hilbert", "analyze-logproduct-stirling-hilbert.py"
)
_ANNIHILATOR = load_module(
    "logproduct_boundary_annihilator",
    "check-logproduct-boundary-annihilators.py",
)
_BLOCK3 = load_module(
    "logproduct_block3_coupling",
    "analyze-logproduct-vertex-syzygies.py",
)


def operator_derivative(operator, prime: int):
    return [
        index * operator[index] % prime
        for index in range(1, len(operator))
    ]


def add_normalized_layer_relation(
    relation,
    degree: int,
    layer: int,
    operator,
    operator_scalar: int,
    base_order: int,
    upper: bool,
    label_indices,
    prime: int,
):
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
            value = (
                operator_scalar
                * operator_value
                * derivative_value
                * _BLOCK3.normalized_layer_coefficient(
                    degree, shift, prime
                )
            ) % prime
            _BLOCK3.add_coefficient(
                relation, label_indices[label], value, prime
            )


def coupling_relation(
    degree: int,
    coupling_layer: int,
    base_order: int,
    upper: bool,
    first_operator,
    label_indices,
    prime: int,
):
    derivative = operator_derivative(first_operator, prime)
    lower_power = _BLOCK3.operator_power(
        first_operator, coupling_layer - 1, prime
    )
    high_power = _ANNIHILATOR.multiply_polynomials(
        lower_power, first_operator, prime
    )
    derivative_lower = _ANNIHILATOR.multiply_polynomials(
        derivative, lower_power, prime
    )
    relation = {}
    add_normalized_layer_relation(
        relation,
        degree,
        coupling_layer + 1,
        high_power,
        1,
        base_order,
        upper,
        label_indices,
        prime,
    )
    add_normalized_layer_relation(
        relation,
        degree,
        coupling_layer,
        derivative_lower,
        coupling_layer,
        base_order,
        upper,
        label_indices,
        prime,
    )
    return relation


def analyze(degree: int = 5, prime: int = 1_000_003):
    block = 2 * degree + 1
    maximum_order = 5 * block
    basis, labels, rows = _ANALYZER.labeled_rows(
        degree, maximum_order + 1, prime
    )
    label_indices = {label: index for index, label in enumerate(labels)}
    first_operator = _ANNIHILATOR.annihilator_coefficients(degree, prime)

    known_relations = []
    for upper in (False, True):
        for layer in range(6):
            onset = max(1, layer) * block
            for base_order in range(maximum_order - onset + 1):
                relation = _BLOCK3.chart_relation(
                    degree,
                    layer,
                    base_order,
                    upper,
                    first_operator,
                    label_indices,
                    prime,
                )
                assert not _BLOCK3.relation_residual(
                    relation, rows, len(basis), prime
                )
                known_relations.append(relation)
        for coupling_layer in (3, 4):
            onset = coupling_layer * block
            for base_order in range(maximum_order - onset + 1):
                relation = coupling_relation(
                    degree,
                    coupling_layer,
                    base_order,
                    upper,
                    first_operator,
                    label_indices,
                    prime,
                )
                assert not _BLOCK3.relation_residual(
                    relation, rows, len(basis), prime
                )
                known_relations.append(relation)

    known_relation_count = len(known_relations)
    known_matrix = _BLOCK3.matrix_from_columns(
        known_relations, len(rows), prime
    )
    known_rank = known_matrix.rank()
    known_dependency = known_relation_count - known_rank
    independent_columns = _BLOCK3.pivot_columns(known_matrix, known_rank)
    known_relations = [known_relations[index] for index in independent_columns]
    known_matrix = _BLOCK3.matrix_from_columns(
        known_relations, len(rows), prime
    )

    block5_candidates = [
        coupling_relation(
            degree,
            5,
            0,
            upper,
            first_operator,
            label_indices,
            prime,
        )
        for upper in (False, True)
    ]
    for relation in block5_candidates:
        assert not _BLOCK3.relation_residual(
            relation, rows, len(basis), prime
        )
    block5_augmented = _BLOCK3.matrix_from_columns(
        known_relations + block5_candidates, len(rows), prime
    )
    block5_candidate_gain = block5_augmented.rank() - known_rank
    assert block5_candidate_gain == 2, block5_candidate_gain
    known_relations = known_relations + block5_candidates
    known_matrix = block5_augmented
    known_rank += block5_candidate_gain
    source_transpose = [[0] * len(rows) for _ in basis]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            source_transpose[column][row_index] = value
    kernel_matrix, nullity = nmod_mat(source_transpose, prime).nullspace()
    assert nullity == known_rank + 2, {
        "nullity": nullity,
        "known_rank": known_rank,
    }

    combined_columns = list(known_relations)
    for kernel_column in range(nullity):
        combined_columns.append({
            row: int(kernel_matrix[row, kernel_column])
            for row in range(len(rows))
            if kernel_matrix[row, kernel_column]
        })
    combined = _BLOCK3.matrix_from_columns(
        combined_columns, len(rows), prime
    )
    pivots = _BLOCK3.pivot_columns(combined, nullity)
    complement_columns = [
        pivot - known_rank for pivot in pivots if pivot >= known_rank
    ]
    assert len(complement_columns) == 2

    pivot_rows = _BLOCK3.pivot_columns(known_matrix.transpose(), known_rank)
    square = nmod_mat([
        [known_matrix[row, column] for column in range(known_rank)]
        for row in pivot_rows
    ], prime)
    inverse = square.inv()

    summaries = []
    for kernel_column in complement_columns:
        right_hand_side = nmod_mat([
            [kernel_matrix[row, kernel_column]] for row in pivot_rows
        ], prime)
        coefficients = inverse * right_hand_side
        support = []
        for row in range(len(rows)):
            value = int(kernel_matrix[row, kernel_column])
            for column in range(known_rank):
                value -= int(known_matrix[row, column]) * int(
                    coefficients[column, 0]
                )
            if value % prime:
                support.append(labels[row])

        lower_layers = [degree + order + exponent for order, exponent in support]
        upper_layers = [degree + order - exponent for order, exponent in support]
        use_lower = max(lower_layers) < max(upper_layers)
        layers = lower_layers if use_lower else upper_layers
        summaries.append({
            "boundary": "lower" if use_lower else "upper",
            "support_size": len(support),
            "order_range": [
                min(order for order, _exponent in support),
                max(order for order, _exponent in support),
            ],
            "layers": sorted(set(layers)),
            "layer_counts": dict(sorted(Counter(layers).items())),
        })

    return {
        "degree": degree,
        "block": block,
        "maximum_order": maximum_order,
        "row_nullity": nullity,
        "known_relation_count": known_relation_count,
        "known_relation_rank": known_rank,
        "known_internal_dependency": known_dependency,
        "block5_candidate_gain": block5_candidate_gain,
        "new_coupling_dimension": 2,
        "new_coupling_summaries": summaries,
    }


def main():
    print(analyze(), flush=True)


if __name__ == "__main__":
    main()
