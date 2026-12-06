"""Verify the multi-layer boundary coupling identities from note 57."""

from __future__ import annotations

import importlib.util
from math import comb
from pathlib import Path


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


def operator_power(operator, power: int, prime: int):
    result = [1]
    for _ in range(power):
        result = _ANNIHILATOR.multiply_polynomials(result, operator, prime)
    return result


def operator_derivative(operator, prime: int):
    return [
        (index * operator[index]) % prime
        for index in range(1, len(operator))
    ]


def unit_coefficient(degree: int, shift: int, prime: int):
    value = comb(degree + shift - 1, shift) if shift else 1
    return (-value if shift % 2 else value) % prime


def add_normalized_layer(
    residual,
    row_map,
    degree: int,
    layer: int,
    operator,
    operator_scalar: int,
    base_order: int,
    upper: bool,
    prime: int,
):
    for derivative_order, operator_value in enumerate(operator):
        if not operator_value:
            continue
        total_order = base_order + derivative_order
        scalar = (
            operator_scalar
            * operator_value
            * _ANNIHILATOR.derivative_scalar(
                base_order, derivative_order, prime
            )
        ) % prime
        for shift in range(min(layer, total_order) + 1):
            order = total_order - shift
            sublayer = layer - shift
            label = _ANNIHILATOR.layer_label(
                degree, order, sublayer, upper
            )
            _ANNIHILATOR.add_row(
                residual,
                row_map[label],
                scalar * unit_coefficient(degree, shift, prime) % prime,
                prime,
            )


def check_degree(degree: int, maximum_layer: int = 4, prime: int = 1_000_003):
    block = 2 * degree + 1
    jets = maximum_layer * block + 3
    _basis, labels, rows = _ANALYZER.labeled_rows(degree, jets, prime)
    row_map = dict(zip(labels, rows))
    first = _ANNIHILATOR.annihilator_coefficients(degree, prime)
    derivative = operator_derivative(first, prime)

    checked = []
    for layer in range(3, maximum_layer + 1):
        high = operator_power(first, layer, prime)
        low = _ANNIHILATOR.multiply_polynomials(
            derivative,
            operator_power(first, layer - 1, prime),
            prime,
        )
        for upper in (False, True):
            for base_order in range(3):
                residual = {}
                add_normalized_layer(
                    residual,
                    row_map,
                    degree,
                    layer + 1,
                    high,
                    1,
                    base_order,
                    upper,
                    prime,
                )
                add_normalized_layer(
                    residual,
                    row_map,
                    degree,
                    layer,
                    low,
                    layer,
                    base_order,
                    upper,
                    prime,
                )
                assert not residual, {
                    "degree": degree,
                    "layer": layer,
                    "upper": upper,
                    "base_order": base_order,
                    "residual_columns": len(residual),
                }
        checked.append(layer)
    return {
        "degree": degree,
        "block": block,
        "coupling_layers": checked,
        "coupling_chains_per_layer": 2,
    }


def main():
    for degree in range(1, 6):
        print(check_degree(degree), flush=True)
    print("boundary coupling identities passed")


if __name__ == "__main__":
    main()
