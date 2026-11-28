"""Audit the four-dimensional logarithm-product local system."""

from __future__ import annotations

import math
from fractions import Fraction

import mpmath as mp


mp.mp.dps = 60


def product_coefficient(n: int) -> Fraction:
    return sum(
        (Fraction((-1) ** n * 2 ** (n - k), k * (n - k)) for k in range(1, n)),
        Fraction(0),
    )


def lambda_01(z: mp.mpc) -> mp.mpf:
    z = mp.mpc(z)
    product = mp.ellipk(z) * mp.ellipk(1 - mp.conj(z))
    return mp.pi / (8 * abs(z * (1 - z)) * mp.re(product))


def two_puncture_radius(a: mp.mpf, b: mp.mpf) -> mp.mpf:
    z = -a / (b - a)
    return abs(b - a) / lambda_01(z)


def main() -> None:
    denominator = 1
    for n in range(2, 501):
        value = product_coefficient(n)
        denominator = math.lcm(denominator, value.denominator)
        if n in (50, 100, 200, 500):
            print(f"N={n:3d} log(D_N)/N={math.log(denominator)/n:.12f}")

    # Exact congruence witnesses for the 1 + 1/2 denominator exponent.
    for p in (101, 103, 107, 109):
        c1 = product_coefficient(p + 1)
        c2 = product_coefficient(2 * p)
        scaled1 = p * c1
        scaled2 = p * p * c2
        assert scaled1.denominator % p != 0
        assert scaled2.denominator % p != 0
        residue1 = scaled1.numerator * pow(scaled1.denominator, -1, p) % p
        residue2 = scaled2.numerator * pow(scaled2.denominator, -1, p) % p
        assert residue1 == 4 % p
        assert residue2 == 2 % p

    c_h = mp.gamma(mp.mpf(1) / 4) ** 4 / (4 * mp.pi**2)
    radius = two_puncture_radius(-mp.mpf(1), -mp.mpf(1) / 2)
    tau = mp.mpf(37) / 32
    assert mp.almosteq(radius, c_h)
    print("universal-cover radius:", mp.nstr(radius, 16))
    print("log(radius):", mp.nstr(mp.log(radius), 16))
    print("tau:", mp.nstr(tau, 16))
    print("universal-cover log margin:", mp.nstr(mp.log(radius) - tau, 16))
    print("univalent Koebe log margin:", mp.nstr(mp.log(2) - tau, 16))

    connection_radius = two_puncture_radius(-mp.mpf(1) / 2, -mp.mpf(1) / 3)
    print("connection-coordinate pair radius:", mp.nstr(connection_radius, 16))
    print(
        "connection-coordinate log margin:",
        mp.nstr(mp.log(connection_radius) - tau, 16),
    )


if __name__ == "__main__":
    main()
