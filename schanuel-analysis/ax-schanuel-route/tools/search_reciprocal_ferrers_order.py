"""Numerically search diagonal orders for reciprocal Ferrers triangles.

This is a discovery tool, not a proof.  It uses double-precision signs on a
rectangular grid to select candidate column orders for later exact Bernstein
certification.
"""

from __future__ import annotations

import argparse
import itertools

import numpy as np
import sympy as sp

from explore_reciprocal_ferrers_lambda3 import PAIRS, log_derivative_column, x, y


X_INTERVAL = (69 / 100, 21 / 25)
Y_INTERVAL = (109 / 120, 11 / 10)


def determinant_sign(matrix: np.ndarray) -> tuple[int, float]:
    row_scale = np.max(np.abs(matrix), axis=1)
    column_scale = np.max(np.abs(matrix), axis=0)
    if np.any(row_scale == 0) or np.any(column_scale == 0):
        return 0, float("-inf")
    scaled = matrix / row_scale[:, None] / column_scale[None, :]
    sign, log_absolute = np.linalg.slogdet(scaled)
    return int(sign), float(log_absolute)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("degree", type=int, choices=(3, 4, 5, 6))
    parser.add_argument("--grid", type=int, default=7)
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument(
        "--curve",
        action="store_true",
        help="sample x=log(2)*r, y=log(3)/r instead of the full rectangle",
    )
    args = parser.parse_args()

    base = tuple(pair for pair in PAIRS if sum(pair) < args.degree)
    expected_base_size = args.degree * (args.degree + 1) // 2
    if len(base) != expected_base_size:
        raise SystemExit(
            f"degree-{args.degree} search needs {expected_base_size} certified "
            f"base columns, found {len(base)}"
        )
    diagonal = tuple((i, args.degree - i) for i in range(args.degree + 1))
    columns = base + diagonal
    size = len(columns)
    symbolic_columns = [log_derivative_column(i, j, size) for i, j in columns]
    symbolic_matrix = sp.Matrix(
        size, size, lambda row, column: symbolic_columns[column][row]
    )
    evaluate = sp.lambdify((x, y), symbolic_matrix, modules="numpy", cse=True)

    if args.curve:
        points = [
            (np.log(2) * r_value, np.log(3) / r_value)
            for r_value in np.linspace(1, 6 / 5, args.grid)
        ]
    else:
        points = list(
            itertools.product(
                np.linspace(*X_INTERVAL, args.grid),
                np.linspace(*Y_INTERVAL, args.grid),
            )
        )
    matrices = [np.asarray(evaluate(x_value, y_value), dtype=float) for x_value, y_value in points]

    # Whether a prefix changes sign depends only on its selected subset.  The
    # order contributes only the parity of the selected columns.  Cache all
    # 2^(d+1)-1 subsets instead of recomputing them along every permutation.
    subset_data = {}
    for subset_size in range(1, len(diagonal) + 1):
        for subset in itertools.combinations(range(len(diagonal)), subset_size):
            selected = list(range(len(base))) + [len(base) + index for index in subset]
            results = [
                determinant_sign(matrix[: len(selected), selected])
                for matrix in matrices
            ]
            subset_signs = {sign for sign, _value in results}
            subset_data[subset] = (
                next(iter(subset_signs)) if len(subset_signs) == 1 and 0 not in subset_signs else 0,
                min(value for _sign, value in results),
            )

    accepted = []
    for permutation in itertools.permutations(range(len(diagonal))):
        signs = []
        minimum_log_absolute = float("inf")
        valid = True
        for added in range(1, len(diagonal) + 1):
            ordered_subset = permutation[:added]
            subset = tuple(sorted(ordered_subset))
            canonical_sign, log_absolute = subset_data[subset]
            minimum_log_absolute = min(minimum_log_absolute, log_absolute)
            if canonical_sign == 0:
                valid = False
                break
            inversions = sum(
                ordered_subset[left] > ordered_subset[right]
                for left in range(added)
                for right in range(left + 1, added)
            )
            signs.append(canonical_sign * (-1) ** inversions)
        if valid:
            accepted.append((tuple(diagonal[index] for index in permutation), tuple(signs), minimum_log_absolute))

    print(
        f"degree={args.degree} domain={'curve' if args.curve else 'rectangle'} "
        f"points={len(points)} "
        f"accepted={len(accepted)}/{sp.factorial(len(diagonal))}"
    )
    for order, signs, margin in accepted[: args.limit]:
        print(f"order={order} signs={signs} min_scaled_logabs={margin:.6g}")
    if len(accepted) > args.limit:
        print(f"... omitted {len(accepted) - args.limit} additional accepted orders")
    if not accepted:
        print("first-prefix diagnostics:")
        for index, pair in enumerate(diagonal):
            selected = list(range(len(base))) + [len(base) + index]
            results = [
                determinant_sign(matrix[: len(selected), selected])
                for matrix in matrices
            ]
            print(
                f"column={pair} signs={sorted({sign for sign, _ in results})} "
                f"min_scaled_logabs={min(value for _, value in results):.6g}"
            )


if __name__ == "__main__":
    main()
