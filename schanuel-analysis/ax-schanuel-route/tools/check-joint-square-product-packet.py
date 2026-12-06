"""Recompute the ledgers in Note 1779.

This checks a conditional auxiliary construction.  It does not prove
functional independence or irrationality of log(2) log(3).
"""

from fractions import Fraction
from math import log, sqrt
import argparse


def floor_fraction(x: Fraction) -> int:
    return x.numerator // x.denominator


def integrated_lcm(x: Fraction, m: int) -> Fraction:
    """Exact evaluation of I_x^m(x), using CDT Definition 6.1."""
    one = Fraction(1)
    scale = max(one, x)
    shift = max(Fraction(0), x - one)
    lo = max(one, x)
    points = {lo, Fraction(m)}
    for j in range(m + 3):
        for point in (1 + j * scale, j * scale - shift, j * x):
            if lo < point < m:
                points.add(point)
    points = sorted(points)
    answer = Fraction(0)
    if x < 1:
        answer += (1 - x) ** 2 / 2
    for left, right in zip(points, points[1:]):
        middle = (left + right) / 2
        hmax = floor_fraction((middle - 1) / scale)
        harmonic = sum((Fraction(1, h) for h in range(1, hmax + 1)), Fraction(0))
        answer += (right - left) * harmonic
        denominator = floor_fraction((middle + shift) / scale)
        if denominator and middle / denominator > x:
            answer += (right * right - left * left) / (2 * denominator)
            answer -= x * (right - left)
    return answer


def triple_singularities(a: int, b: int):
    a_plus = a + sqrt(a * a - 1)
    b_plus = b + sqrt(b * b - 1)
    a_minus, b_minus = 1 / a_plus, 1 / b_plus
    rows = []
    for a_power, a_factor in ((-2, a_minus**2), (0, 1.0), (2, a_plus**2)):
        for b_sign, b_factor in ((-1, b_minus), (1, b_plus)):
            z = a_factor * b_factor
            rows.append((a_power, b_sign, z, z * z / (z - 1)))
    return rows


def modular_nullity(matrix, prime: int) -> int:
    rows = len(matrix)
    cols = len(matrix[0])
    rank = 0
    for col in range(cols):
        pivot = next((i for i in range(rank, rows) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][col], prime - 2, prime)
        matrix[rank] = [(entry * inverse) % prime for entry in matrix[rank]]
        for i in range(rank + 1, rows):
            multiplier = matrix[i][col]
            if multiplier:
                matrix[i] = [
                    (entry - multiplier * pivot_entry) % prime
                    for entry, pivot_entry in zip(matrix[i], matrix[rank])
                ]
        rank += 1
    return cols - rank


def recurrence_probe():
    """Finite-field evidence only: this is not an infinite recurrence proof."""
    prime = 1_000_000_007
    count = 240

    def legendre_values(parameter):
        values = [1, parameter]
        for n in range(1, count - 1):
            values.append(
                ((2 * n + 1) * parameter * values[-1] - n * values[-2])
                * pow(n + 1, prime - 2, prime)
                % prime
            )
        return values

    ua, ub = legendre_values(3), legendre_values(5)
    sequence = [ua[n] * ua[n] % prime * ub[n] % prime for n in range(count)]

    def nullity(order, degree):
        matrix = [
            [
                pow(n, j, prime) * sequence[n + k] % prime
                for k in range(order + 1)
                for j in range(degree + 1)
            ]
            for n in range(count - order)
        ]
        return modular_nullity(matrix, prime)

    for order in range(1, 6):
        assert all(nullity(order, degree) == 0 for degree in range(21))
    assert all(nullity(6, degree) == 0 for degree in range(11))
    assert nullity(6, 11) == 1
    print("finite-field recurrence probe: first relation at (shift order, degree)=(6,11)")
    print("  search box: shift order <= 5, polynomial degree <= 20; 240 terms")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--recurrence-probe", action="store_true")
    args = parser.parse_args()

    # The deliberately optimistic rank-27 ledger: the old 17 functions plus
    # a second ten-function block.  It is not a valid packet by itself.
    rank = 27
    tau_flat = Fraction(4) - Fraction(20, rank * rank)
    assert tau_flat == Fraction(2896, 729)
    trial_x = Fraction(12, 7)
    lcm_integral = integrated_lcm(trial_x, rank)
    assert lcm_integral == Fraction(44842321, 720720)
    tau_sharp_upper = Fraction(2, rank * rank) * (15 * trial_x + lcm_integral)
    assert tau_sharp_upper == Fraction(63375121, 262702440)
    tau_upper = tau_flat + tau_sharp_upper
    assert tau_upper == Fraction(1106977681, 262702440)

    rho = Fraction(1287, 2516)
    analytic_gap_lower = log(256 * float(rho)) - float(tau_upper)
    surplus_lower = analytic_gap_lower - 10 / rank
    assert surplus_lower > 0

    singularities = triple_singularities(3, 5)
    expected_y = (
        -8.86966226419371e-06,
        -0.119832177482237,
        -0.0113519212621507,
        11.0113519212622,
        4.84295465087002,
        337.276886396274,
    )
    for row, expected in zip(singularities, expected_y):
        assert abs(row[3] - expected) < 1e-11 * max(1, abs(expected))

    print("joint square/product packet checks: ok")
    print(f"rank-27 tau_flat={float(tau_flat):.12f} ({tau_flat})")
    print(f"I_(12/7)^27(12/7)={float(lcm_integral):.12f} ({lcm_integral})")
    print(f"rank-27 tau_sharp <= {float(tau_sharp_upper):.12f} ({tau_sharp_upper})")
    print(f"rank-27 tau <= {float(tau_upper):.12f} ({tau_upper})")
    print(f"optimistic analytic gap >= {analytic_gap_lower:.12f}")
    print(f"optimistic surplus over 10/27 >= {surplus_lower:.12f}")
    print("triple-product singularities:")
    for a_power, b_sign, z, y in singularities:
        print(f"  a^{a_power:+d} b^{b_sign:+d}: z={z:.12g}, y={y:.12g}")

    if args.recurrence_probe:
        recurrence_probe()


if __name__ == "__main__":
    main()
