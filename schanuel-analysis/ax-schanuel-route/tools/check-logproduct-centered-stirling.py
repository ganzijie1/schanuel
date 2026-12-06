"""Centered Stirling normal form for the one-center log-product matrix."""

from __future__ import annotations

import importlib.util
from math import comb, factorial
from pathlib import Path

from flint import nmod_mat


_RADIAL_PATH = Path(__file__).with_name("check-logproduct-radial-anchor.py")
_SPEC = importlib.util.spec_from_file_location("logproduct_radial_anchor", _RADIAL_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_RADIAL = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_RADIAL)

dense_rank = _RADIAL.dense_rank
monomials = _RADIAL.monomials
radial_rows = _RADIAL.radial_rows


def exact_rank(rows, columns: int, prime: int) -> int:
    """Use FLINT for the larger exact finite-field rank computations."""
    dense = [[0] * columns for _ in rows]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            dense[row_index][column] = value
    return nmod_mat(dense, prime).rank()

def stirling_second(maximum: int, prime: int):
    values = [[0] * (maximum + 1) for _ in range(maximum + 1)]
    values[0][0] = 1
    for n in range(1, maximum + 1):
        for k in range(1, n + 1):
            values[n][k] = (
                values[n - 1][k - 1] + k * values[n - 1][k]
            ) % prime
    return values


def centered_basis(degree: int):
    return [
        (i, j, first_order, second_order)
        for i in range(degree + 1)
        for j in range(degree + 1)
        for first_order in range(2 * degree + 1)
        for second_order in range(2 * degree + 1)
    ]


def centered_rows(
    degree: int,
    jets: int,
    prime: int,
    a_value: int = 1,
):
    """Coefficient rows in the centered ordinary-y basis."""
    basis = centered_basis(degree)
    stirling = stirling_second(jets, prime)
    inverse_factorial = [pow(factorial(n), -1, prime) for n in range(jets)]
    rows: dict[tuple[int, int], dict[int, int]] = {}

    for column, (i, j, first_order, second_order) in enumerate(basis):
        additive_degree = i + j
        first_factorial = factorial(first_order) % prime
        second_factorial = factorial(second_order) % prime
        for order in range(jets):
            for first_power in range(first_order, order + 1):
                first_value = (
                    first_factorial
                    * stirling[first_power][first_order]
                    * inverse_factorial[first_power]
                ) % prime
                if not first_value:
                    continue
                for second_power in range(second_order, order - first_power + 1):
                    polynomial_power = order - first_power - second_power
                    if polynomial_power > additive_degree:
                        continue
                    second_value = (
                        second_factorial
                        * stirling[second_power][second_order]
                        * inverse_factorial[second_power]
                    ) % prime
                    exponent = i - j + first_power - second_power
                    value = (
                        comb(additive_degree, polynomial_power)
                        * first_value
                        * second_value
                        * pow(a_value, j + second_power, prime)
                    ) % prime
                    if not value:
                        continue
                    row = rows.setdefault((order, exponent), {})
                    row[column] = (row.get(column, 0) + value) % prime

    return basis, [row for row in rows.values() if row]


def centered_anchor(basis, prime: int):
    minus_half = -pow(2, -1, prime) % prime
    minus_two_thirds = -2 * pow(3, -1, prime) % prime
    return {
        column: pow(minus_half, first_order, prime)
        * pow(minus_two_thirds, second_order, prime)
        % prime
        for column, (i, j, first_order, second_order) in enumerate(basis)
        if i == 0 and j == 0
    }


def check_case(degree: int, jets: int, prime: int = 1_000_003):
    original_basis, original_rows = radial_rows(degree, 1, jets, prime)
    centered_basis_value, centered = centered_rows(degree, jets, prime)
    columns = len(original_basis)
    assert columns == len(centered_basis_value)

    original_rank = exact_rank(original_rows, columns, prime)
    original_anchor_rank = exact_rank(
        original_rows + [_RADIAL.anchor_row(original_basis)], columns, prime
    )
    centered_rank = exact_rank(centered, columns, prime)
    centered_anchor_rank = exact_rank(
        centered + [centered_anchor(centered_basis_value, prime)], columns, prime
    )
    result = {
        "degree": degree,
        "jets": jets,
        "columns": columns,
        "original_rank": original_rank,
        "centered_rank": centered_rank,
        "original_anchor_gain": original_anchor_rank - original_rank,
        "centered_anchor_gain": centered_anchor_rank - centered_rank,
    }
    assert original_rank == centered_rank, result
    assert original_anchor_rank - original_rank == centered_anchor_rank - centered_rank
    return result


def main():
    for degree in (1, 2, 3):
        critical = (degree + 1) * (2 * degree + 1)
        below = check_case(degree, critical - 1)
        at = check_case(degree, critical)
        print(below, flush=True)
        print(at, flush=True)
        assert below["centered_rank"] < below["columns"]
        assert below["centered_anchor_gain"] == 1
        assert at["centered_rank"] == at["columns"]
    print("centered Stirling normal form passed")


if __name__ == "__main__":
    main()
