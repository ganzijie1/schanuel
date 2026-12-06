"""Test whether the terminal jet row space is a truncated-source submodule."""

from __future__ import annotations

import importlib.util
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


def dense_rows(rows, columns: int):
    dense = [[0] * columns for _ in rows]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            dense[row_index][column] = value
    return dense


def multiplication_targets(basis, degree: int, generator: str):
    """Return c -> M(c) for multiplication on the finite source box."""
    index = {monomial: column for column, monomial in enumerate(basis)}
    targets = [None] * len(basis)
    for column, (i, j, first_order, second_order) in enumerate(basis):
        target = None
        if generator == "r" and i < degree:
            target = (i + 1, j, first_order, second_order)
        elif generator == "u" and j > 0:
            # The rectangle coordinate is u^(degree-j).
            target = (i, j - 1, first_order, second_order)
        elif generator == "X" and first_order < 2 * degree:
            target = (i, j, first_order + 1, second_order)
        elif generator == "Y" and second_order < 2 * degree:
            target = (i, j, first_order, second_order + 1)
        if target is not None:
            targets[column] = index[target]
    return targets


def pullback_row(row, targets, prime: int):
    """Compute f composed with M: (M^*f)(c)=f(Mc)."""
    return {
        source: row[target] % prime
        for source, target in enumerate(targets)
        if target is not None and row.get(target, 0) % prime
    }


def sum_rows(rows, prime: int):
    total = {}
    for row in rows:
        for column, value in row.items():
            total[column] = (total.get(column, 0) + value) % prime
            if not total[column]:
                del total[column]
    return total


def check_case(degree: int, saturation: int, prime: int = 1_000_003):
    jets = saturation - 1
    basis, _labels, rows = _ANALYZER.labeled_rows(degree, jets, prime)
    columns = len(basis)
    dense = dense_rows(rows, columns)
    base_rank = nmod_mat(dense, prime).rank()
    targets = {
        generator: multiplication_targets(basis, degree, generator)
        for generator in ("r", "u", "X", "Y")
    }

    gains = {}
    transformed = {}
    for generator, generator_targets in targets.items():
        transformed[generator] = [
            pullback_row(row, generator_targets, prime) for row in rows
        ]
        gains[generator] = (
            nmod_mat(dense + dense_rows(transformed[generator], columns), prime).rank()
            - base_rank
        )

    lefschetz_rows = [
        sum_rows(
            [transformed[generator][row_index] for generator in targets], prime
        )
        for row_index in range(len(rows))
    ]
    gains["r+u+X+Y"] = (
        nmod_mat(dense + dense_rows(lefschetz_rows, columns), prime).rank()
        - base_rank
    )
    return {
        "degree": degree,
        "jets": jets,
        "columns": columns,
        "rank": base_rank,
        "cokernel": columns - base_rank,
        "dual_action_rank_gains": gains,
    }


def main():
    verified_saturation = {1: 6, 2: 15, 3: 28}
    results = [
        check_case(degree, saturation)
        for degree, saturation in verified_saturation.items()
    ]
    for result in results:
        print(result, flush=True)
    assert any(
        gain
        for result in results
        for gain in result["dual_action_rank_gains"].values()
    ), "unexpected full source-module stability"
    print("source-module stability diagnostic passed")


if __name__ == "__main__":
    main()
