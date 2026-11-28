"""Audit X(z)=z^2/(z^2-3z+1) for the log-product connection problem."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import mpmath as mp


mp.mp.dps = 60


def power_sum(n: int, k: int) -> int:
    if n == 0:
        return 2
    if n == 1:
        return 3
    previous, current = 2, 3
    for _ in range(2, n + 1):
        previous, current = current, 3 * current - k * previous
    return current


def f_coefficient(n: int) -> Fraction:
    return Fraction(-(power_sum(n, 2) - power_sum(n, 1)), n)


def g_coefficient(n: int) -> Fraction:
    return Fraction(-(power_sum(n, 3) - power_sum(n, 1)), n)


def product_coefficient(n: int) -> Fraction:
    return sum(
        (f_coefficient(k) * g_coefficient(n - k) for k in range(1, n)),
        Fraction(0),
    )


def lambda_01(z: mp.mpc) -> mp.mpf:
    z = mp.mpc(z)
    product = mp.ellipk(z) * mp.ellipk(1 - mp.conj(z))
    return mp.pi / (8 * abs(z * (1 - z)) * mp.re(product))


def two_puncture_radius(a: mp.mpc, b: mp.mpc) -> mp.mpf:
    return abs(b - a) / lambda_01(-a / (b - a))


def punctures() -> list[mp.mpc]:
    return [
        (3 - mp.sqrt(5)) / 2,
        (3 + mp.sqrt(5)) / 2,
        mp.mpf(1) / 2,
        mp.mpf(1),
        mp.mpf(1) / 2 + 1j * mp.sqrt(3) / 6,
        mp.mpf(1) / 2 - 1j * mp.sqrt(3) / 6,
    ]


def residue(value: Fraction, p: int) -> int:
    assert value.denominator % p != 0
    return value.numerator * pow(value.denominator, -1, p) % p


def main() -> None:
    denominator = 1
    for n in range(2, 501):
        denominator = math.lcm(denominator, product_coefficient(n).denominator)
        if n in (50, 100, 200, 500):
            print(f"N={n:3d} log(D_N)/N={math.log(denominator)/n:.12f}")

    for p in (101, 103, 107, 109):
        assert residue(p * product_coefficient(2 * p + 2), p) == 4
        assert residue(p * p * product_coefficient(4 * p), p) == 2

    candidates = [
        (two_puncture_radius(a, b), a, b)
        for a, b in itertools.combinations(punctures(), 2)
    ]
    radius, a, b = min(candidates, key=lambda row: row[0])
    tau = mp.mpf(37) / 64
    print("minimum pair radius:", mp.nstr(radius, 16))
    print("minimum pair:", mp.nstr(a, 16), mp.nstr(b, 16))
    print("pair log margin:", mp.nstr(mp.log(radius) - tau, 16))
    print("required exp(tau):", mp.nstr(mp.exp(tau), 16))
    print("Koebe upper radius:", mp.nstr(2 * (3 - mp.sqrt(5)), 16))


if __name__ == "__main__":
    main()
