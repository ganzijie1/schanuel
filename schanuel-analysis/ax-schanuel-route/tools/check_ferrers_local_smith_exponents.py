"""Exact local Smith-exponent regressions for Note 758."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_small_r_ferrers_leading import partitions  # noqa: E402
from search_reciprocal_ferrers_order_exact import corrected_column  # noqa: E402


S = sp.Symbol("s")
RING = sp.QQ.poly_ring(S)


def valuation(polynomial) -> int:
    terms = sp.Poly(polynomial, S).terms()
    return min(monomial[0] for monomial, _coefficient in terms)


def check(counts: tuple[int, ...]) -> None:
    pairs = tuple((i, j) for j, count in enumerate(counts) for i in range(count))
    size = len(pairs)
    columns = [corrected_column(i, j, size) for i, j in pairs]
    matrix = sp.zeros(size)
    for row in range(size):
        for col in range(size):
            matrix[row, col] = sum(
                int(coefficient) * S ** (x_power - y_power + row)
                for (x_power, y_power), coefficient in columns[col][row].items()
            )
    smith = smith_normal_form(matrix, domain=RING)
    actual = [valuation(smith[index, index]) for index in range(size)]
    expected = sorted(2 * depth for count in counts for depth in range(count))
    assert actual == expected


def main() -> None:
    checked = 0
    for total in range(1, 10):
        for counts in partitions(total):
            check(counts)
            checked += 1
    assert checked == 96
    print(f"Ferrers local Smith exponents: accepted ({checked} shapes)")


if __name__ == "__main__":
    main()

