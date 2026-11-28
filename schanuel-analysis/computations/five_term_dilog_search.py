"""Verify and search the positive-power five-term dilogarithm family."""

from __future__ import annotations

import argparse
import math
from fractions import Fraction

import mpmath as mp


mp.mp.dps = 80


def lambda_01(z: mp.mpc) -> mp.mpf:
    z = mp.mpc(z)
    product = mp.ellipk(z) * mp.ellipk(1 - mp.conj(z))
    return mp.pi / (8 * abs(z * (1 - z)) * mp.re(product))


def as_mpf(q: Fraction) -> mp.mpf:
    return mp.mpf(q.numerator) / q.denominator


def two_puncture_radius(a: Fraction, b: Fraction) -> mp.mpf:
    aa, bb = as_mpf(a), as_mpf(b)
    z = -aa / (bb - aa)
    return abs(bb - aa) / lambda_01(z)


def five_term_arguments(a: int, b: int) -> dict[Fraction, Fraction]:
    """Combined argument -> coefficient for log(2)log(3)."""
    A, B = 2**a, 3**b
    raw = [
        (1, Fraction(1 - A, B)),
        (1, Fraction(1 - B, A)),
        (-1, Fraction((1 - A) * (1 - B), A * B)),
        (-1, Fraction(1 - A)),
        (-1, Fraction(1 - B)),
    ]
    result: dict[Fraction, Fraction] = {}
    for coefficient, argument in raw:
        result[argument] = result.get(argument, Fraction(0)) + Fraction(
            coefficient, a * b
        )
    return {argument: coefficient for argument, coefficient in result.items() if coefficient}


def geometric_denominator(a: int, b: int) -> int:
    A, B = 2**a, 3**b
    g1 = math.gcd(A - 1, B)
    g2 = math.gcd(B - 1, A)
    return A * B // (g1 * g2)


def punctures(a: int, b: int) -> list[Fraction]:
    L = geometric_denominator(a, b)
    return [Fraction(1, L * q) for q in five_term_arguments(a, b)]


def best_pair_bound(a: int, b: int) -> tuple[mp.mpf, tuple[Fraction, Fraction]]:
    points = punctures(a, b)
    candidates = [
        (two_puncture_radius(points[i], points[j]), (points[i], points[j]))
        for i in range(len(points))
        for j in range(i + 1, len(points))
    ]
    return min(candidates, key=lambda item: item[0])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bound", type=int, default=12)
    args = parser.parse_args()

    value = mp.polylog(2, -mp.mpf(1) / 3) - mp.polylog(2, mp.mpf(1) / 3)
    value -= mp.polylog(2, -2)
    print("three-term identity error:", mp.nstr(value - mp.log(2) * mp.log(3), 8))

    records = []
    for a in range(1, args.bound + 1):
        for b in range(1, args.bound + 1):
            A, B = 2**a, 3**b
            L = geometric_denominator(a, b)
            direct_lcm = math.lcm(
                *(argument.denominator for argument in five_term_arguments(a, b))
            )
            assert L == direct_lcm
            moment = Fraction((A - 1) * (B - 1) * (A + B - 1), A * B * a * b)
            direct_moment = sum(
                coefficient * argument
                for argument, coefficient in five_term_arguments(a, b).items()
            )
            assert moment == direct_moment and moment != 0
            radius, pair = best_pair_bound(a, b)
            records.append((radius, a, b, L, pair))

            # Check the exceptional cancellation proof when it occurs.
            if B - 1 == A * (A - 1):
                assert L == B
                assert Fraction(1 - A, B) != Fraction(1 - B)

    records.sort(reverse=True, key=lambda row: row[0])
    tau = mp.mpf(13) / 9
    print("largest exact two-puncture upper bounds:")
    for radius, a, b, L, pair in records[:10]:
        print(
            f"a={a:2d} b={b:2d} L={L:<8d} R={float(radius):.12f} "
            f"log(R)-tau={float(mp.log(radius)-tau):.12f} pair={pair}"
        )

    c_h = mp.gamma(mp.mpf(1) / 4) ** 4 / (4 * mp.pi**2)
    uniform = mp.mpf(2) / 3 * (c_h + mp.log(2))
    print("uniform all-positive-exponent bound:", mp.nstr(uniform, 16))
    print("uniform log(bound)-tau:", mp.nstr(mp.log(uniform) - tau, 16))


if __name__ == "__main__":
    main()
