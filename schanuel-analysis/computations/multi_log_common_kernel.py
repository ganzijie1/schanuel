"""Analytic screen for common-kernel approximants to several prime logarithms.

For primes p_1=2,p_2=3,... use endpoints

    q_1 = 1/2,
    q_j = 1 - p_{j-1}/p_j.

The connection logarithms log(1-q_j) form a triangular integral basis for
log(p_1),...,log(p_m).  The script computes the critical values of

    phi(t)^2 / (t-1)^(m+1),  phi(t)=t product_j(t-q_j),

and the exact dominant/recessive exponential gap.  Overall rational scaling
does not affect this ratio.  This is an analytic candidate screen; it does not
claim a complete denominator or holonomy proof.
"""

from __future__ import annotations

import argparse
import math
from fractions import Fraction

import numpy as np
from numpy.polynomial import Polynomial


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)


def endpoints(count: int) -> list[Fraction]:
    result = [Fraction(1, 2)]
    for index in range(1, count):
        result.append(Fraction(PRIMES[index] - PRIMES[index - 1], PRIMES[index]))
    return result


def phase_data(count: int) -> tuple[float, float, float, list[float]]:
    points = endpoints(count)
    roots = [0.0] + [float(point) for point in points]
    phi = Polynomial.fromroots(roots)
    pole_order = count + 1

    # Numerator of d/dt(phi^2/(t-1)^r).
    critical_polynomial = (
        2 * phi.deriv() * Polynomial((-1.0, 1.0)) - pole_order * phi
    )
    critical_roots = [
        root.real
        for root in critical_polynomial.roots()
        if abs(root.imag) < 1e-7
    ]

    def phase(value: float) -> float:
        return float(phi(value) ** 2 / (value - 1) ** pole_order)

    dominant = max(abs(phase(root)) for root in critical_roots if root > 1)
    left, right = 0.0, max(roots)
    interval_candidates = [left, right] + [
        root for root in critical_roots if left < root < right
    ]
    recessive = max(abs(phase(root)) for root in interval_candidates)
    gap = math.log(dominant / recessive)
    return dominant, recessive, gap, critical_roots


def convolve(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def polynomial_from_roots(roots: list[Fraction]) -> list[Fraction]:
    coefficients = [Fraction(1)]
    for root in roots:
        coefficients = convolve(coefficients, [-root, Fraction(1)])
    return coefficients


def shifted_coefficients(coefficients: list[Fraction]) -> list[Fraction]:
    """Coefficients of p(1+u), in ascending powers of u."""
    result = [Fraction(0)] * len(coefficients)
    for degree, coefficient in enumerate(coefficients):
        for power in range(degree + 1):
            result[power] += coefficient * math.comb(degree, power)
    return result


def rational_part(coefficients, pole_order, upper: Fraction) -> Fraction:
    result = Fraction(0)
    lower = Fraction(-1)
    for degree, coefficient in enumerate(coefficients):
        exponent = degree - pole_order + 1
        if exponent:
            result += Fraction(coefficient, exponent) * (
                upper**exponent - lower**exponent
            )
    return result


def exact_denominator_types(count: int, limit: int) -> tuple[int, list[float], list[int]]:
    points = endpoints(count)
    phi = polynomial_from_roots([Fraction(0)] + points)
    scale = math.lcm(*(coefficient.denominator for coefficient in phi))
    shifted = shifted_coefficients(phi)
    integer_polynomial = [int(scale * coefficient) for coefficient in shifted]
    pole_base = count + 1
    base = [
        scale ** (pole_base - 2) * coefficient
        for coefficient in convolve(integer_polynomial, integer_polynomial)
    ]

    power = [1]
    common_denominators = [1] * count
    bounded_extras = [1] * count
    for n in range(1, limit + 1):
        power = convolve(power, base)
        pole_order = pole_base * n
        rational_parts = [
            -rational_part(power, pole_order, point - 1) for point in points
        ]
        partial_sum = Fraction(0)
        lcm_bound = math.lcm(*range(1, pole_order + 2))
        for index, value in enumerate(rational_parts):
            partial_sum -= value
            denominator = partial_sum.denominator
            if (scale * lcm_bound) % denominator:
                raise AssertionError(
                    f"denominator bound failed at m={count}, n={n}, index={index}"
                )
            common_denominators[index] = math.lcm(
                common_denominators[index], denominator
            )
            extra = denominator // math.gcd(denominator, lcm_bound)
            bounded_extras[index] = math.lcm(bounded_extras[index], extra)

    types = [math.log(value) / limit for value in common_denominators]
    return scale, types, bounded_extras


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-count", type=int, default=10)
    parser.add_argument("--exact-count", type=int, default=0)
    parser.add_argument("--exact-limit", type=int, default=60)
    args = parser.parse_args()
    if not 1 <= args.max_count <= len(PRIMES):
        raise ValueError(f"max-count must be between 1 and {len(PRIMES)}")

    print("m r endpoints log_gap gap/r")
    for count in range(1, args.max_count + 1):
        _, _, gap, _ = phase_data(count)
        endpoint_text = ",".join(str(value) for value in endpoints(count))
        print(
            f"{count:2d} {count + 1:2d} {endpoint_text:35s} "
            f"{gap:14.10f} {gap / (count + 1):12.10f}"
        )
    if args.exact_count:
        if not 1 <= args.exact_count <= args.max_count:
            raise ValueError("exact-count must be between 1 and max-count")
        print("\nexact denominator audit")
        print("m scale types bounded_extras")
        for count in range(1, args.exact_count + 1):
            scale, types, extras = exact_denominator_types(
                count, args.exact_limit
            )
            print(
                f"{count:2d} {scale:5d} "
                f"{','.join(f'{value:.8f}' for value in types):55s} "
                f"{extras}"
            )


if __name__ == "__main__":
    main()
