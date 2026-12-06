"""High-precision subset-DP search on the actual reciprocal trajectory."""

from __future__ import annotations

import argparse
import itertools

import mpmath as mp

try:
    from .explore_reciprocal_ferrers_lambda3 import PAIRS
    from .search_reciprocal_ferrers_order_exact import corrected_column
except ImportError:
    from explore_reciprocal_ferrers_lambda3 import PAIRS
    from search_reciprocal_ferrers_order_exact import corrected_column


def evaluate(polynomial, x_value, y_value):
    x_degree = max((monomial[0] for monomial in polynomial), default=0)
    y_degree = max((monomial[1] for monomial in polynomial), default=0)
    x_powers = [mp.mpf(1)]
    y_powers = [mp.mpf(1)]
    for _ in range(x_degree):
        x_powers.append(x_powers[-1] * x_value)
    for _ in range(y_degree):
        y_powers.append(y_powers[-1] * y_value)
    return mp.fsum(
        coefficient * x_powers[a] * y_powers[b]
        for (a, b), coefficient in polynomial.items()
    )


def scaled_minor_sign(matrix, selected):
    size = len(selected)
    minor = mp.matrix([[matrix[row][column] for column in selected] for row in range(size)])
    for row in range(size):
        scale = max(abs(minor[row, column]) for column in range(size))
        if scale == 0:
            return 0
        for column in range(size):
            minor[row, column] /= scale
    for column in range(size):
        scale = max(abs(minor[row, column]) for row in range(size))
        if scale == 0:
            return 0
        for row in range(size):
            minor[row, column] /= scale
    try:
        determinant = mp.det(minor)
    except (TypeError, ZeroDivisionError):
        return 0
    # A value this close to working precision is treated as unresolved.
    if abs(determinant) < mp.power(10, -(mp.mp.dps - 50)):
        return 0
    return 1 if determinant > 0 else -1


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("degree", type=int, choices=(6, 7))
    parser.add_argument("--grid", type=int, default=9)
    parser.add_argument("--dps", type=int, default=800)
    parser.add_argument("--candidate", action="store_true")
    args = parser.parse_args()
    mp.mp.dps = args.dps

    base = tuple(pair for pair in PAIRS if sum(pair) < args.degree)
    diagonal = tuple((i, args.degree - i) for i in range(args.degree + 1))
    pairs = base + diagonal
    size = len(pairs)
    columns = [corrected_column(i, j, size) for i, j in pairs]

    matrices = []
    for index in range(args.grid):
        r_value = mp.mpf(1) + mp.mpf(1) / 5 * index / (args.grid - 1)
        x_value = mp.log(2) * r_value
        y_value = mp.log(3) / r_value
        matrices.append(
            [[evaluate(columns[column][row], x_value, y_value) for column in range(size)] for row in range(size)]
        )

    if args.candidate:
        candidates = {
            6: ((5, 1), (6, 0), (4, 2), (2, 4), (1, 5), (0, 6), (3, 3)),
            7: ((7, 0), (5, 2), (4, 3), (6, 1), (3, 4), (2, 5), (1, 6), (0, 7)),
        }
        order = candidates[args.degree]
        indices = [diagonal.index(pair) for pair in order]
        for added in range(1, len(indices) + 1):
            selected = list(range(len(base))) + [len(base) + index for index in indices[:added]]
            signs = [scaled_minor_sign(matrix, selected) for matrix in matrices]
            print(f"candidate_prefix={len(base)+added} signs={signs}", flush=True)
        return

    valid = {(): ()}
    for subset_size in range(1, len(diagonal) + 1):
        accepted = 0
        for subset in itertools.combinations(range(len(diagonal)), subset_size):
            predecessors = [index for index in subset if tuple(value for value in subset if value != index) in valid]
            if not predecessors:
                continue
            selected = list(range(len(base))) + [len(base) + index for index in subset]
            signs = [scaled_minor_sign(matrix, selected) for matrix in matrices]
            if 0 not in signs and len(set(signs)) == 1:
                last = predecessors[0]
                predecessor = tuple(value for value in subset if value != last)
                valid[subset] = valid[predecessor] + (last,)
                accepted += 1
                if subset_size == 1:
                    print(f"first column={diagonal[last]} signs={signs}", flush=True)
        print(f"level={subset_size} extendible_mp_subsets={accepted}", flush=True)

    full = tuple(range(len(diagonal)))
    if full in valid:
        print("curve order=", tuple(diagonal[index] for index in valid[full]))
    else:
        print("no curve order found")


if __name__ == "__main__":
    main()
