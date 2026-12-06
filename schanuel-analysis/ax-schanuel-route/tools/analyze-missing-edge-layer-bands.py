#!/usr/bin/env python3
"""Profile radial saturation of missing-edge frequency-layer prefixes."""

from __future__ import annotations

import argparse
import math

from flint import nmod_mat


def cutoff(degree: int) -> int:
    return (8 * degree * degree + 11 * degree + 4) // 4


def phi_powers(maximum_c: int, order: int, prime: int):
    phi = [pow(math.factorial(index + 1), -1, prime) for index in range(order + 1)]
    powers = [[0] * (order + 1) for _ in range(maximum_c + 1)]
    powers[0][0] = 1
    for exponent in range(1, maximum_c + 1):
        previous = powers[exponent - 1]
        current = powers[exponent]
        for left, value in enumerate(previous):
            if not value:
                continue
            for right in range(order - left + 1):
                current[left + right] = (
                    current[left + right] + value * phi[right]
                ) % prime
    return powers


def frequency_pairs(degree: int, maximum_layer: int):
    return [
        (c, d)
        for c in range(2 * degree + 1)
        for d in range(2 * degree + 1)
        if c + d <= maximum_layer
    ]


def row_count(degree: int, order: int) -> int:
    return sum(2 * (degree + q) + 1 for q in range(order))


def selected_row_count(degree: int, order: int) -> int:
    block = 2 * degree + 1
    return sum(
        block
        + 2 * q
        - 3 * (q // block)
        - ((q // block) % 2)
        for q in range(order)
    )


def dimension_crossing(degree: int, columns: int) -> int:
    order = 0
    while row_count(degree, order) < columns:
        order += 1
    return order


def selected_dimension_crossing(degree: int, columns: int) -> int:
    order = 0
    while selected_row_count(degree, order) < columns:
        order += 1
    return order


def coefficient_matrix(
    degree: int,
    maximum_layer: int,
    order: int,
    powers,
    prime: int,
):
    pairs = frequency_pairs(degree, maximum_layer)
    columns = [
        (i, j, c, d)
        for c, d in pairs
        for i in range(1, degree + 1)
        for j in range(degree + 1)
    ]
    rows = [
        (q, a_exponent)
        for q in range(order)
        for a_exponent in range(2 * (degree + q) + 1)
    ]
    matrix = nmod_mat(len(rows), len(columns), prime)
    for column, (i, j, c, d) in enumerate(columns):
        difference = i - j
        amplitude = i + j
        base_a = degree + 2 * c + difference
        base_b = degree + 2 * d - difference
        for row, (q, a_exponent) in enumerate(rows):
            b_exponent = 2 * (degree + q) - a_exponent
            value = 0
            for h in range(amplitude + 1):
                delta_a = a_exponent - base_a - h
                delta_b = b_exponent - base_b - h
                if delta_a < 0 or delta_b < 0 or delta_a % 2 or delta_b % 2:
                    continue
                alpha = delta_a // 2
                beta = delta_b // 2
                value += (
                    powers[c][alpha]
                    * powers[d][beta]
                    * math.comb(amplitude, h)
                )
            matrix[row, column] = value % prime
    return matrix, len(columns)


def first_saturation(
    degree: int,
    maximum_layer: int,
    powers,
    prime: int,
):
    pair_count = len(frequency_pairs(degree, maximum_layer))
    columns = degree * (degree + 1) * pair_count
    raw_crossing = dimension_crossing(degree, columns)
    selected_crossing = selected_dimension_crossing(degree, columns)
    limit = cutoff(degree)
    for order in range(max(maximum_layer + 1, raw_crossing), limit + 1):
        matrix, actual_columns = coefficient_matrix(
            degree, maximum_layer, order, powers, prime
        )
        rank = matrix.rank()
        if rank == actual_columns:
            return raw_crossing, selected_crossing, order, actual_columns
    return raw_crossing, selected_crossing, None, columns


def profile(degree: int, prime: int):
    limit = cutoff(degree)
    powers = phi_powers(2 * degree, limit, prime)
    result = []
    for layer in range(4 * degree + 1):
        raw_crossing, selected_crossing, saturation, columns = first_saturation(
            degree, layer, powers, prime
        )
        result.append(
            {
                "layer": layer,
                "columns": columns,
                "raw_crossing": raw_crossing,
                "selected_crossing": selected_crossing,
                "saturation": saturation,
                "selected_delay": (
                    None
                    if saturation is None
                    else saturation - selected_crossing
                ),
            }
        )
    return {"degree": degree, "cutoff": limit, "layers": result}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for degree in args.degrees:
        data = profile(degree, args.prime)
        print(f"L={degree} Q={data['cutoff']} prime={args.prime}", flush=True)
        for item in data["layers"]:
            print(
                "  C={layer:2d} cols={columns:4d} "
                "raw={raw_crossing:2d} selected={selected_crossing:2d} "
                "sat={saturation!s:>4} delay={selected_delay!s:>4}".format(
                    **item
                ),
                flush=True,
            )


if __name__ == "__main__":
    main()
