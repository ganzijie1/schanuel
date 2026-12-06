"""Inspect terminal cofactor signs for the positive centered anchor."""

from __future__ import annotations

import argparse
import importlib.util
from math import comb, factorial, gcd, lcm
from pathlib import Path

import sympy as sp
from flint import fmpq_mat


def load_module(filename: str, name: str):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load_module("analyze-logproduct-anchor-base-locus.py", "anchor_base_locus")
MINOR = load_module("analyze-terminal-full-minor.py", "terminal_full_minor")


def sign(value):
    return (value > 0) - (value < 0)


def analyze(
    degree: int,
    jets: int,
    show_polynomials: bool = False,
    polynomial_exponents: set[int] | None = None,
    row_factorial_normalize: bool = False,
):
    basis, labels, matrix = ANALYZER.rational_matrix(degree, jets + 1)
    old_rows = []
    for row, (order, exponent) in enumerate(labels):
        if order >= jets:
            continue
        left, right = MINOR.central_bounds(degree, order)
        if left <= exponent <= right:
            old_rows.append(row)

    even_quota, odd_quota, trace_kernel = MINOR.parity_quotas(degree, jets, len(old_rows))
    left, right = MINOR.central_bounds(degree, jets)
    base = left
    if trace_kernel > 0 and base % 2 != 0:
        base += 1
    elif trace_kernel < 0 and base % 2 == 0:
        base += 1
    terminal_exponents = set(
        [n for n in range(base, right + 1) if n % 2 == 0][:even_quota]
        + [n for n in range(base, right + 1) if n % 2 != 0][:odd_quota]
    )
    terminal_rows = [
        row for row, label in enumerate(labels)
        if label[0] == jets and label[1] in terminal_exponents
    ]
    selected = old_rows + terminal_rows
    square_rows = []
    for row in selected:
        scale = factorial(labels[row][0]) if row_factorial_normalize else 1
        square_rows.append([
            scale * matrix[row, column] for column in range(matrix.ncols())
        ])
    square = fmpq_mat(square_rows)
    assert square.nrows() == square.ncols() and square.det()

    anchor = fmpq_mat(len(basis), 1)
    for column, (i, j, first, second) in enumerate(basis):
        if i == 0 and j == 0:
            anchor[column, 0] = 2**second
    coefficients = square.transpose().solve(anchor)
    terminal_coefficients = [coefficients[len(old_rows) + index, 0] for index in range(len(terminal_rows))]
    signed = [
        (labels[row][1], sign(value))
        for row, value in zip(terminal_rows, terminal_coefficients)
    ]

    coefficient_pairs = [
        (int(coefficients[index, 0].p), int(coefficients[index, 0].q))
        for index in range(len(basis))
    ]
    common_denominator = 1
    for _numerator, denominator in coefficient_pairs:
        common_denominator = lcm(common_denominator, denominator)
    primitive_coordinates = [
        numerator * (common_denominator // denominator)
        for numerator, denominator in coefficient_pairs
    ]
    content = 0
    for coordinate in primitive_coordinates:
        content = gcd(content, abs(coordinate))
    if content:
        primitive_coordinates = [coordinate // content for coordinate in primitive_coordinates]
    primitive_height = max(abs(coordinate) for coordinate in primitive_coordinates)
    determinant = square.det()

    basis_index = {entry: index for index, entry in enumerate(basis)}
    spectral_transform = fmpq_mat(len(basis), len(basis))
    frequency_degree = 2 * degree
    for new_column, (i, j, first_node, second_node) in enumerate(basis):
        for first_power in range(first_node + 1):
            for second_power in range(second_node + 1):
                old_row = basis_index[(i, j, first_power, second_power)]
                spectral_transform[old_row, new_column] = (
                    comb(first_node, first_power) * comb(second_node, second_power)
                )
    spectral_square = square * spectral_transform
    spectral_inverse = spectral_square.inv()
    lowest_spectral_columns = [
        column for column, (i, j, _first, _second) in enumerate(basis)
        if i == 0 and j == 0
    ]
    spectral_sign_profiles = []
    spectral_polynomials = []
    p, q = sp.symbols("p q")
    for local, row in enumerate(terminal_rows):
        square_row = len(old_rows) + local
        signs = [sign(spectral_inverse[column, square_row]) for column in lowest_spectral_columns]
        spectral_sign_profiles.append((
            labels[row][1],
            signs.count(-1),
            signs.count(0),
            signs.count(1),
        ))
        if show_polynomials and (
            polynomial_exponents is None or labels[row][1] in polynomial_exponents
        ):
            polynomial = 0
            for column in lowest_spectral_columns:
                _i, _j, first_node, second_node = basis[column]
                value = spectral_inverse[column, square_row]
                coefficient = sp.Rational(int(value.p), int(value.q))
                polynomial += coefficient * p**first_node * q**second_node
            spectral_polynomials.append((labels[row][1], sp.factor(polynomial)))
    result = {
        "degree": degree,
        "jets": jets,
        "row_factorial_normalize": row_factorial_normalize,
        "terminal_exponents": [labels[row][1] for row in terminal_rows],
        "nonzero_terminal_cofactors": sum(value != 0 for value in terminal_coefficients),
        "terminal_cofactor_signs": signed,
        "all_same_nonzero_sign": len({sign(value) for value in terminal_coefficients if value}) <= 1,
        "square_determinant_num_bits": abs(int(determinant.p)).bit_length(),
        "square_determinant_den_bits": int(determinant.q).bit_length(),
        "cramer_common_denominator_bits": common_denominator.bit_length(),
        "cramer_projective_content_bits": content.bit_length(),
        "cramer_primitive_height_bits": primitive_height.bit_length(),
        "spectral_cofactor_sign_profiles": spectral_sign_profiles,
        "sign_definite_terminal_exponents": [
            exponent
            for exponent, negative, _zero, positive in spectral_sign_profiles
            if negative == 0 or positive == 0
        ],
    }
    if show_polynomials:
        result["spectral_cofactor_polynomials"] = spectral_polynomials
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--jets", type=int, required=True)
    parser.add_argument("--show-polynomials", action="store_true")
    parser.add_argument("--polynomial-exponents", type=int, nargs="*")
    parser.add_argument("--row-factorial-normalize", action="store_true")
    args = parser.parse_args()
    exponent_filter = set(args.polynomial_exponents) if args.polynomial_exponents is not None else None
    for key, value in analyze(
        args.degree,
        args.jets,
        args.show_polynomials,
        exponent_filter,
        args.row_factorial_normalize,
    ).items():
        print(f"{key}: {value}", flush=True)


if __name__ == "__main__":
    main()
