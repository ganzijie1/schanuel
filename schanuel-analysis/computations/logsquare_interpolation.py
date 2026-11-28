"""Three-point interpolation forms for 4*log(2)*log(3).

For each Rodrigues order n, combine the ell=0,1,2 columns so that the
polynomial coefficient has the same value at Z=2,3,9.  The resulting single
rational linear form directly targets

    5*f(2) + 4*f(3) - f(9) = 4*log(2)*log(3),

where f(Z)=log^2(1-1/Z).
"""

import argparse
from fractions import Fraction
from math import gcd, lcm

import mpmath as mp

from kawashima_logsquare_pade import (
    evaluate_form,
    harmonic_numbers,
    pade_polynomial,
    to_mpf,
)


POINTS = (Fraction(2), Fraction(3), Fraction(9))
WEIGHTS = (5, 4, -1)


def primitive_kernel_vector(row_a: list[Fraction], row_b: list[Fraction]) -> list[int]:
    """Return a primitive integer cross product orthogonal to two rows."""
    cross = [
        row_a[1] * row_b[2] - row_a[2] * row_b[1],
        row_a[2] * row_b[0] - row_a[0] * row_b[2],
        row_a[0] * row_b[1] - row_a[1] * row_b[0],
    ]
    common_denominator = lcm(*(value.denominator for value in cross))
    integers = [int(value * common_denominator) for value in cross]
    common_divisor = gcd(*(abs(value) for value in integers))
    if common_divisor == 0:
        raise ArithmeticError("interpolation constraints have rank below two")
    integers = [value // common_divisor for value in integers]
    first_nonzero = next(value for value in integers if value)
    if first_nonzero < 0:
        integers = [-value for value in integers]
    return integers


def interpolation_form(n: int, harmonics: list[Fraction]):
    values = []
    for ell in range(3):
        polynomial = pade_polynomial(n, ell)
        values.append(
            [evaluate_form(polynomial, point, harmonics) for point in POINTS]
        )

    row_a = [values[ell][0][0] - values[ell][1][0] for ell in range(3)]
    row_b = [values[ell][0][0] - values[ell][2][0] for ell in range(3)]
    combination = primitive_kernel_vector(row_a, row_b)

    common_coefficients = [
        sum(combination[ell] * values[ell][point_index][0] for ell in range(3))
        for point_index in range(3)
    ]
    if not (common_coefficients[0] == common_coefficients[1] == common_coefficients[2]):
        raise ArithmeticError("exact interpolation identity failed")
    coefficient = common_coefficients[0]
    rational_part = sum(
        WEIGHTS[point_index]
        * combination[ell]
        * values[ell][point_index][1]
        for point_index in range(3)
        for ell in range(3)
    )
    denominator = lcm(coefficient.denominator, rational_part.denominator)
    return combination, coefficient, rational_part, denominator


def rate(value: mp.mpf, n: int) -> float:
    return float(mp.log(abs(value)) / n)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--orders", default="5,10,15,20,25,30,35,40,50,60")
    args = parser.parse_args()
    orders = [int(item) for item in args.orders.split(",")]

    mp.mp.dps = max(150, 10 * max(orders))
    harmonics = harmonic_numbers(2 * max(orders) + 3)
    target = 4 * mp.log(2) * mp.log(3)

    print(
        " n   log|L|/n log|S-Q/C|/n log den(Q/C)/n "
        "log(q*err)/n log||c||/n"
    )
    for n in orders:
        combination, coefficient, rational_part, denominator = interpolation_form(
            n, harmonics
        )
        linear_form = to_mpf(coefficient) * target - to_mpf(rational_part)
        approximation = rational_part / coefficient
        approximation_error = target - to_mpf(approximation)
        approximation_denominator = approximation.denominator
        max_combination = max(abs(value) for value in combination)
        print(
            f"{n:2d} {rate(linear_form,n):11.6f} "
            f"{rate(approximation_error,n):14.6f} "
            f"{float(mp.log(approximation_denominator)/n):16.6f} "
            f"{rate(approximation_denominator*approximation_error,n):14.6f} "
            f"{float(mp.log(max_combination)/n):12.6f}"
        )


if __name__ == "__main__":
    main()
