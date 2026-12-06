"""Verify the first two boundary-annihilator blocks of note 56."""

from __future__ import annotations

import importlib.util
from math import comb, factorial
from pathlib import Path


_ANALYZER_PATH = Path(__file__).with_name(
    "analyze-logproduct-stirling-hilbert.py"
)
_SPEC = importlib.util.spec_from_file_location(
    "logproduct_stirling_hilbert", _ANALYZER_PATH
)
assert _SPEC is not None and _SPEC.loader is not None
_ANALYZER = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_ANALYZER)


def multiply_polynomials(left, right, prime: int):
    result = [0] * (len(left) + len(right) - 1)
    for i, left_value in enumerate(left):
        for j, right_value in enumerate(right):
            result[i + j] = (
                result[i + j] + left_value * right_value
            ) % prime
    return result


def annihilator_coefficients(degree: int, prime: int):
    result = [1]
    for frequency in range(2 * degree + 1):
        result = multiply_polynomials(
            result, [(-frequency) % prime, 1], prime
        )
    return result


def add_row(target, source, scalar: int, prime: int):
    if not scalar:
        return
    for column, value in source.items():
        updated = (target.get(column, 0) + scalar * value) % prime
        if updated:
            target[column] = updated
        elif column in target:
            del target[column]


def derivative_scalar(base_order: int, derivative_order: int, prime: int):
    return (
        factorial(base_order + derivative_order)
        * pow(factorial(base_order), -1, prime)
        % prime
    )


def layer_label(degree: int, order: int, layer: int, upper: bool):
    exponent = degree + order - layer if upper else layer - degree - order
    return order, exponent


def verify_identity(
    row_map,
    degree: int,
    operator,
    base_order: int,
    layer: int,
    correction_order: int | None,
    correction_scalar: int,
    upper: bool,
    prime: int,
):
    relation = {}
    for derivative_order, operator_value in enumerate(operator):
        if not operator_value:
            continue
        order = base_order + derivative_order
        scalar = (
            operator_value
            * derivative_scalar(base_order, derivative_order, prime)
        ) % prime
        add_row(
            relation,
            row_map[layer_label(degree, order, layer, upper)],
            scalar,
            prime,
        )
        if correction_order is not None and order >= correction_order:
            corrected = order - correction_order
            add_row(
                relation,
                row_map[
                    layer_label(degree, corrected, 0, upper)
                ],
                -correction_scalar * scalar % prime,
                prime,
            )
    assert not relation, {
        "degree": degree,
        "base_order": base_order,
        "layer": layer,
        "upper": upper,
        "residual_columns": len(relation),
    }


def check_degree(degree: int, prime: int = 1_000_003):
    block = 2 * degree + 1
    jets = 2 * block + 3
    _basis, labels, rows = _ANALYZER.labeled_rows(degree, jets, prime)
    row_map = dict(zip(labels, rows))
    first = annihilator_coefficients(degree, prime)
    second = multiply_polynomials(first, first, prime)

    for upper in (False, True):
        for base_order in range(3):
            verify_identity(
                row_map,
                degree,
                first,
                base_order,
                layer=0,
                correction_order=None,
                correction_scalar=0,
                upper=upper,
                prime=prime,
            )
            verify_identity(
                row_map,
                degree,
                first,
                base_order,
                layer=1,
                correction_order=1,
                correction_scalar=degree,
                upper=upper,
                prime=prime,
            )
            verify_identity(
                row_map,
                degree,
                second,
                base_order,
                layer=2,
                correction_order=2,
                correction_scalar=comb(degree, 2),
                upper=upper,
                prime=prime,
            )
    return {
        "degree": degree,
        "block": block,
        "first_block_chains": 4,
        "second_block_new_chains": 2,
    }


def main():
    for degree in range(1, 6):
        print(check_degree(degree), flush=True)
    print("boundary annihilator identities passed")


if __name__ == "__main__":
    main()
