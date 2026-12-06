"""Extract the graded rank profile of the centered log-product jet matrix."""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter
from math import comb, factorial
from pathlib import Path

from flint import nmod_mat


_CENTERED_PATH = Path(__file__).with_name(
    "check-logproduct-centered-stirling.py"
)
_SPEC = importlib.util.spec_from_file_location(
    "logproduct_centered_stirling", _CENTERED_PATH
)
assert _SPEC is not None and _SPEC.loader is not None
_CENTERED = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_CENTERED)


def labeled_rows(
    degree: int,
    jets: int,
    prime: int,
    a_value: int = 1,
):
    """Build the matrix of Theorem 3.1 in its natural (q,n) row order."""
    basis = _CENTERED.centered_basis(degree)
    stirling = _CENTERED.stirling_second(jets, prime)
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
                for second_power in range(
                    second_order, order - first_power + 1
                ):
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
                    if value:
                        row = rows.setdefault((order, exponent), {})
                        row[column] = (row.get(column, 0) + value) % prime

    labels = sorted(key for key, row in rows.items() if row)
    return basis, labels, [rows[label] for label in labels]


def column_rank_profile(rows, columns: int, prime: int):
    """Return the lexicographically first independent row labels."""
    dense_transpose = [[0] * len(rows) for _ in range(columns)]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            dense_transpose[column][row_index] = value

    reduced, rank = nmod_mat(dense_transpose, prime).rref()
    pivot_columns = []
    for row_index in range(rank):
        for column in range(len(rows)):
            if reduced[row_index, column]:
                pivot_columns.append(column)
                break
    assert len(pivot_columns) == rank
    return pivot_columns


def analyze(degree: int, prime: int):
    critical = (degree + 1) * (2 * degree + 1)
    basis, labels, rows = labeled_rows(degree, critical, prime)
    pivots = column_rank_profile(rows, len(basis), prime)
    pivot_orders = Counter(labels[index][0] for index in pivots)
    increments = [pivot_orders[order] for order in range(critical)]
    available = [2 * degree + 2 * order + 1 for order in range(critical)]
    deficits = [left - right for left, right in zip(available, increments)]
    block = 2 * degree + 1
    return {
        "degree": degree,
        "block": block,
        "critical": critical,
        "columns": len(basis),
        "rank": len(pivots),
        "increments": increments,
        "deficits": deficits,
        "block_deficits": [
            deficits[start : min(start + block, critical)]
            for start in range(0, critical, block)
        ],
    }


def first_syzygies(degree: int, prime: int):
    """Return the first four row relations, appearing in order 2L+1."""
    block = 2 * degree + 1
    basis, labels, rows = labeled_rows(degree, block + 1, prime)
    dense_transpose = [[0] * len(rows) for _ in basis]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            dense_transpose[column][row_index] = value
    kernel, nullity = nmod_mat(dense_transpose, prime).nullspace()
    relations = []
    for kernel_column in range(nullity):
        support = []
        leading = None
        for row_index, label in enumerate(labels):
            value = int(kernel[row_index, kernel_column])
            if value:
                if leading is None:
                    leading = value
                normalized = value * pow(leading, -1, prime) % prime
                if normalized > prime // 2:
                    normalized -= prime
                support.append((label, normalized))
        relations.append(support)
    return relations
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--first-relations", action="store_true")
    args = parser.parse_args()
    for degree in args.degrees:
        result = analyze(degree, args.prime)
        print(result, flush=True)
        assert result["rank"] == result["columns"], result
        if args.first_relations:
            relations = first_syzygies(degree, args.prime)
            print({
                "degree": degree,
                "first_syzygy_count": len(relations),
                "first_syzygies": relations,
            }, flush=True)


if __name__ == "__main__":
    main()
