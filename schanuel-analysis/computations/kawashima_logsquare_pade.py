"""Exact Rodrigues-Pade data for log^2(1-1/Z), following Kawashima 2026."""

import argparse
from fractions import Fraction
from math import comb, factorial, lcm, log

import mpmath as mp


def adjoint_step(coefficients: list[int], n: int) -> list[int]:
    """Apply (-d/dt)^n t^n(t-1)^n to an integer polynomial."""
    product = [0] * (len(coefficients) + 2 * n)
    for degree, coefficient in enumerate(coefficients):
        for j in range(n + 1):
            product[degree + n + j] += (
                coefficient * comb(n, j) * (-1) ** (n - j)
            )

    result = [0] * (len(product) - n)
    for degree in range(n, len(product)):
        result[degree - n] = (
            (-1) ** n
            * product[degree]
            * factorial(degree)
            // factorial(degree - n)
        )
    return result


def pade_polynomial(n: int, ell: int) -> list[Fraction]:
    coefficients = [0] * ell + [1]
    coefficients = adjoint_step(adjoint_step(coefficients, n), n)
    denominator = factorial(n) ** 2
    return [Fraction(value, denominator) for value in coefficients]


def harmonic_numbers(size: int) -> list[Fraction]:
    values = [Fraction(0)]
    for k in range(1, size + 1):
        values.append(values[-1] + Fraction(1, k))
    return values


def evaluate_form(
    coefficients: list[Fraction], z: Fraction, harmonics: list[Fraction]
) -> tuple[Fraction, Fraction]:
    p_value = sum(
        coefficient * z**degree
        for degree, coefficient in enumerate(coefficients)
    )
    q_value = Fraction(0)
    for degree, coefficient in enumerate(coefficients):
        for moment_degree in range(degree):
            moment = (
                Fraction(0)
                if moment_degree == 0
                else 2 * harmonics[moment_degree] / Fraction(moment_degree + 1)
            )
            q_value += (
                coefficient * z ** (degree - 1 - moment_degree) * moment
            )
    return p_value, q_value


def to_mpf(value: Fraction) -> mp.mpf:
    return mp.mpf(value.numerator) / value.denominator


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-order", type=int, default=40)
    args = parser.parse_args()

    mp.mp.dps = max(100, 8 * args.max_order)
    harmonics = harmonic_numbers(2 * args.max_order + 3)

    for z in (Fraction(2), Fraction(3), Fraction(9)):
        target = mp.log(1 - 1 / to_mpf(z)) ** 2
        print(f"Z={z} target={mp.nstr(target, 20)}")
        for ell in range(3):
            rows = []
            for n in range(1, args.max_order + 1):
                coefficients = pade_polynomial(n, ell)
                p_value, q_value = evaluate_form(coefficients, z, harmonics)
                remainder = abs(to_mpf(p_value) * target - to_mpf(q_value))
                denominator = lcm(p_value.denominator, q_value.denominator)
                if n == args.max_order:
                    rows.append(
                        {
                            "ell": ell,
                            "n": n,
                            "log_remainder/n": float(mp.log(remainder) / n),
                            "log_main/n": float(mp.log(abs(to_mpf(p_value))) / n),
                            "log_denominator/n": log(denominator) / n,
                        }
                    )
            print(rows[0])


if __name__ == "__main__":
    main()

