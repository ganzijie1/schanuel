"""Exact rational-grid search for corrected reciprocal diagonal orders.

This avoids the severe sign instability of double-precision determinants at
degree six.  Euler columns are generated as sparse integer coefficient maps,
then evaluated in FLINT's exact rational matrices.
"""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction

from flint import fmpq, fmpq_mat

try:
    from .explore_reciprocal_ferrers_lambda3 import PAIRS
except ImportError:
    from explore_reciprocal_ferrers_lambda3 import PAIRS


Polynomial = dict[tuple[int, int], int]


def corrected_column(i: int, j: int, size: int) -> list[Polynomial]:
    values: list[Polynomial] = [{(0, 0): 1}]
    for _ in range(size - 1):
        current = values[-1]
        following: Polynomial = {}
        for (x_degree, y_degree), coefficient in current.items():
            following[(x_degree, y_degree)] = (
                following.get((x_degree, y_degree), 0)
                + (x_degree - y_degree) * coefficient
            )
            if i:
                monomial = (x_degree + 1, y_degree)
                following[monomial] = following.get(monomial, 0) + i * coefficient
            if j:
                monomial = (x_degree, y_degree + 1)
                following[monomial] = following.get(monomial, 0) - j * coefficient
        values.append({monomial: value for monomial, value in following.items() if value})
    return values


def evaluate(polynomial: Polynomial, x_value: fmpq, y_value: fmpq) -> fmpq:
    x_degree = max((monomial[0] for monomial in polynomial), default=0)
    y_degree = max((monomial[1] for monomial in polynomial), default=0)
    x_powers = [fmpq(1)]
    y_powers = [fmpq(1)]
    for _ in range(x_degree):
        x_powers.append(x_powers[-1] * x_value)
    for _ in range(y_degree):
        y_powers.append(y_powers[-1] * y_value)
    return sum(
        (fmpq(coefficient) * x_powers[a] * y_powers[b] for (a, b), coefficient in polynomial.items()),
        fmpq(0),
    )


def rational_grid(count: int) -> list[tuple[fmpq, fmpq]]:
    x0, x1 = Fraction(69, 100), Fraction(21, 25)
    y0, y1 = Fraction(109, 120), Fraction(11, 10)
    def axis(left: Fraction, right: Fraction) -> list[Fraction]:
        if count == 1:
            return [(left + right) / 2]
        return [left + (right - left) * index / (count - 1) for index in range(count)]
    return [
        (fmpq(xv.numerator, xv.denominator), fmpq(yv.numerator, yv.denominator))
        for xv, yv in itertools.product(axis(x0, x1), axis(y0, y1))
    ]


def sign(value: fmpq) -> int:
    return 1 if value > 0 else -1 if value < 0 else 0


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("degree", type=int, choices=(3, 4, 5, 6, 7))
    parser.add_argument("--grid", type=int, default=3)
    args = parser.parse_args()

    base = tuple(pair for pair in PAIRS if sum(pair) < args.degree)
    diagonal = tuple((i, args.degree - i) for i in range(args.degree + 1))
    pairs = base + diagonal
    size = len(pairs)
    columns = [corrected_column(i, j, size) for i, j in pairs]
    matrices = []
    for x_value, y_value in rational_grid(args.grid):
        matrices.append(
            [[evaluate(columns[column][row], x_value, y_value) for column in range(size)] for row in range(size)]
        )

    valid: dict[tuple[int, ...], tuple[int, ...]] = {(): ()}
    for subset_size in range(1, len(diagonal) + 1):
        accepted = 0
        for subset in itertools.combinations(range(len(diagonal)), subset_size):
            predecessors = [index for index in subset if tuple(value for value in subset if value != index) in valid]
            if not predecessors:
                continue
            selected = list(range(len(base))) + [len(base) + index for index in subset]
            determinant_signs = []
            for matrix in matrices:
                minor = fmpq_mat([[matrix[row][column] for column in selected] for row in range(len(selected))])
                determinant_signs.append(sign(minor.det()))
            if 0 not in determinant_signs and len(set(determinant_signs)) == 1:
                last = predecessors[0]
                predecessor = tuple(value for value in subset if value != last)
                valid[subset] = valid[predecessor] + (last,)
                accepted += 1
                if subset_size == 1:
                    print(
                        f"first column={diagonal[last]} exact_sign={determinant_signs[0]:+d}",
                        flush=True,
                    )
        print(f"level={subset_size} extendible_exact_subsets={accepted}", flush=True)

    full = tuple(range(len(diagonal)))
    if full in valid:
        order = tuple(diagonal[index] for index in valid[full])
        print(f"exact rational-grid order={order}")
    else:
        print("no exact rational-grid order found")


if __name__ == "__main__":
    main()
