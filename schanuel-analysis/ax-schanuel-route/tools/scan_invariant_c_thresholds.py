"""High-precision discovery scan of full-triangle signs versus c=xy."""

from __future__ import annotations

import argparse

import mpmath as mp

try:
    from .search_reciprocal_ferrers_order_exact import corrected_column
except ImportError:
    from search_reciprocal_ferrers_order_exact import corrected_column


def evaluate(polynomial, x_value, y_value):
    x_powers = [mp.mpf(1)]
    y_powers = [mp.mpf(1)]
    for _ in range(max((a for a, _b in polynomial), default=0)):
        x_powers.append(x_powers[-1] * x_value)
    for _ in range(max((b for _a, b in polynomial), default=0)):
        y_powers.append(y_powers[-1] * y_value)
    return mp.fsum(
        coefficient * x_powers[a] * y_powers[b]
        for (a, b), coefficient in polynomial.items()
    )


def determinant_sign(columns, c_value, t_value):
    size = len(columns)
    x_value = (mp.sqrt(t_value * t_value + 4 * c_value) + t_value) / 2
    y_value = c_value / x_value
    matrix = mp.matrix(
        [[evaluate(columns[column][row], x_value, y_value) for column in range(size)] for row in range(size)]
    )
    for row in range(size):
        scale = max(abs(matrix[row, column]) for column in range(size))
        for column in range(size):
            matrix[row, column] /= scale
    for column in range(size):
        scale = max(abs(matrix[row, column]) for row in range(size))
        for row in range(size):
            matrix[row, column] /= scale
    determinant = mp.det(matrix)
    return 1 if determinant > 0 else -1


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--minimum-degree", type=int, default=2)
    parser.add_argument("--maximum-degree", type=int, default=7)
    parser.add_argument("--dps", type=int, default=300)
    args = parser.parse_args()
    mp.mp.dps = args.dps

    c_values = [mp.mpf(value) / 100 for value in range(50, 87, 2)]
    t_values = [mp.mpf("-0.40"), mp.mpf("-0.24"), mp.mpf("-0.09")]
    for degree in range(args.minimum_degree, args.maximum_degree + 1):
        pairs = tuple((i, d - i) for d in range(degree + 1) for i in range(d + 1))
        size = len(pairs)
        columns = [corrected_column(i, j, size) for i, j in pairs]
        for t_value in t_values:
            signs = [determinant_sign(columns, c_value, t_value) for c_value in c_values]
            transitions = [
                (str(c_values[index]), str(c_values[index + 1]))
                for index in range(len(c_values) - 1)
                if signs[index] != signs[index + 1]
            ]
            actual_sign = determinant_sign(columns, mp.log(2) * mp.log(3), t_value)
            print(
                f"degree={degree} t={t_value} actual_sign={actual_sign:+d} "
                f"c_transitions={transitions}",
                flush=True,
            )


if __name__ == "__main__":
    main()
