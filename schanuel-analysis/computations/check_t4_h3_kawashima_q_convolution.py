"""Exact low-memory scan of q-direction Kawashima row convolutions."""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from math import comb, factorial, gcd, lcm
from pathlib import Path

import sympy as sp

from check_t4_h3_kawashima_multik_smith import pade_row


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-KAWASHIMA-Q-CONVOLUTION-BEZOUT-AUDIT.md"


def endpoint_one_channels(s: int, q: int) -> list[list[Fraction]]:
    """Return the shifted k=1 row as s channel polynomials of degree <= s."""
    low, boundary, _ = pade_row(s, q, 1)
    endpoint = boundary[0]
    channels = []
    for j in range(s):
        channel = [value / endpoint for value in low[j * s : (j + 1) * s]]
        channel.append(boundary[j] / endpoint)
        channels.append(channel)
    assert channels[0][s] == 1
    assert all(channels[j][s] == 0 for j in range(1, s))
    return channels


def combine_rows(
    rows: list[list[list[Fraction]]], weights: list[int | Fraction]
) -> list[list[Fraction]]:
    return [
        [sum((Fraction(a) * row[j][d] for a, row in zip(weights, rows)), Fraction())
         for d in range(len(rows[0][j]))]
        for j in range(len(rows[0]))
    ]


def max_nonendpoint_degree(channels: list[list[Fraction]]) -> int:
    degrees = [
        d
        for j, channel in enumerate(channels)
        for d, value in enumerate(channel)
        if value and not (j == 0 and d == len(channel) - 1)
    ]
    return max(degrees, default=-1)


def common_top_zero_depth(channels: list[list[Fraction]]) -> int:
    """Number of top degrees below the marked endpoint zero in every channel."""
    s = len(channels)
    depth = 0
    for degree in range(s - 1, -1, -1):
        if any(channels[j][degree] for j in range(s)):
            break
        depth += 1
    return depth


def primitive_stats(channels: list[list[Fraction]]) -> tuple[int, int, int]:
    values = [value for channel in channels for value in channel]
    denominator = reduce(lcm, (value.denominator for value in values), 1)
    integers = [int(value * denominator) for value in values]
    content = reduce(gcd, (abs(value) for value in integers), 0)
    primitive = [value // content for value in integers]
    endpoint = primitive[len(channels[0]) - 1]
    return abs(endpoint), max(map(abs, primitive)), max(map(abs, primitive)).bit_length()


def forward_difference_weights(order: int) -> list[int]:
    return [(-1) ** (order - i) * comb(order, i) for i in range(order + 1)]


def extrapolation_weights(order: int) -> list[int]:
    """Lagrange weights at the preceding integer; their sum is one."""
    return [(-1) ** i * comb(order + 1, i + 1) for i in range(order + 1)]


def solve_common_top_band(
    rows: list[list[list[Fraction]]], depth: int
) -> list[Fraction] | None:
    """Find weights of sum one killing the top `depth` degrees in every channel."""
    s = len(rows[0])
    equations = [[Fraction(1) for _ in rows]]
    rhs = [Fraction(1)]
    for degree in range(s - 1, s - 1 - depth, -1):
        for channel in range(s):
            equations.append([row[channel][degree] for row in rows])
            rhs.append(Fraction(0))
    matrix = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in row]
                        for row in equations])
    target = sp.Matrix([sp.Rational(x.numerator, x.denominator) for x in rhs])
    try:
        solution, parameters = sp.linsolve((matrix, target)), None
        point = next(iter(solution), None)
    except ValueError:
        point = None
    if point is None:
        return None
    symbols = set().union(*(value.free_symbols for value in point))
    substitution = {symbol: 0 for symbol in symbols}
    return [Fraction(value.subs(substitution)) for value in point]


def best_common_band(rows: list[list[list[Fraction]]]) -> tuple[int, list[Fraction]]:
    best = solve_common_top_band(rows, 0)
    assert best is not None
    depth = 0
    for candidate_depth in range(1, len(rows[0]) + 1):
        candidate = solve_common_top_band(rows, candidate_depth)
        if candidate is None:
            break
        best = candidate
        depth = candidate_depth
    return depth, best


def multiply_t(channel: list[Fraction]) -> list[Fraction]:
    return [Fraction(0)] + channel


def multiply_one_plus_t(channel: list[Fraction]) -> list[Fraction]:
    return [channel[0]] + [channel[d] + channel[d - 1] for d in range(1, len(channel))] + [channel[-1]]


def adjacent_skeleton_residual(
    left: list[list[Fraction]], right: list[list[Fraction]]
) -> list[list[Fraction]]:
    """t*right-(1+t)*left; top endpoint and newest-root skeleton cancel."""
    return [
        [a - b for a, b in zip(multiply_t(right[j]), multiply_one_plus_t(left[j]))]
        for j in range(len(left))
    ]


def main() -> None:
    assert REPORT.exists()
    records = []
    for s in range(3, 13):
        q0 = s // 2
        q_values = list(range(q0, s))
        rows = [endpoint_one_channels(s, q) for q in q_values]
        for q, row in zip(q_values, rows):
            assert row[s - 1][s - 1] == Fraction(-q**s, factorial(s - 1))

        # Pure differences are homogeneous endpoint-zero corrections.
        diff_depths = []
        extrap_depths = []
        extrap_bits = []
        for order in range(1, len(rows)):
            for start in range(len(rows) - order):
                packet = rows[start : start + order + 1]
                difference = combine_rows(packet, forward_difference_weights(order))
                assert difference[0][s] == 0
                diff_depths.append(common_top_zero_depth(difference))
                extrapolation = combine_rows(packet, extrapolation_weights(order))
                assert extrapolation[0][s] == 1
                extrap_depths.append(common_top_zero_depth(extrapolation))
                extrap_bits.append(primitive_stats(extrapolation)[2])

        depth, weights = best_common_band(rows)
        optimized = combine_rows(rows, weights)
        assert common_top_zero_depth(optimized) == depth
        assert optimized[0][s] == 1
        grade, height, bits = primitive_stats(optimized)

        layer_count = len(rows)
        top_minor = sp.Matrix([
            [sp.Rational(rows[column][s - layer_count + line][s - 1].numerator,
                         rows[column][s - layer_count + line][s - 1].denominator)
             for column in range(layer_count)]
            for line in range(layer_count)
        ])
        top_determinant = top_minor.det()
        assert top_determinant != 0

        residual_degrees = []
        residual_bits = []
        for q, left, right in zip(q_values, rows, rows[1:]):
            residual = adjacent_skeleton_residual(left, right)
            assert len(residual[0]) == s + 2
            assert residual[0][s + 1] == 0
            assert residual[s - 1][s] == Fraction(-(q + 1) ** s + q**s,
                                                   factorial(s - 1))
            residual_degrees.append(max_nonendpoint_degree(residual))
            residual_bits.append(primitive_stats(residual)[2])

        records.append((s, len(rows), max(diff_depths, default=0),
                        max(extrap_depths, default=0), depth, tuple(weights),
                        min(primitive_stats(row)[2] for row in rows),
                        min(extrap_bits, default=0), grade, bits,
                        1 if top_determinant > 0 else -1,
                        tuple(residual_degrees), tuple(residual_bits)))

    expected_metrics = {
        3: (2, 2, 5, 2, 2),
        4: (2, 10, 15, 3, 10),
        5: (3, 13, 20, 3, 13),
        6: (3, 26, 37, 40, 26),
        7: (4, 30, 47, 80, 30),
        8: (4, 53, 74, 25_515, 53),
        9: (5, 59, 82, 25_515, 59),
        10: (5, 94, 123, 9_029_615_616, 94),
        11: (6, 101, 138, 54_177_693_696, 101),
        12: (6, 126, 166, 481_250_000_000, 126),
    }
    assert {row[0]: (row[1], row[6], row[7], row[8], row[9]) for row in records} == expected_metrics

    print("KAWASHIMA_Q_CONVOLUTION_CHECK: PASS")
    print("s layers max_diff_band max_affine_band optimal_band weights "
          "best_single_bits best_extrap_bits grade optimized_bits "
          "top_minor_sign residual_degrees residual_bits")
    for row in records:
        print(*row)


if __name__ == "__main__":
    main()
