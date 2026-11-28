"""Arithmetic audit for the structured degree-d ramified pullbacks."""

from __future__ import annotations

import argparse
import itertools
import math
from fractions import Fraction

import mpmath as mp
import numpy as np


mp.mp.dps = 50


def polynomial_coefficients(d: int) -> tuple[list[int], list[int], list[int]]:
    """Return ascending coefficients of Q_d, A_d-z^d, and A_d."""
    a = [0] * (d + 1)
    for k in range(d):
        a[k] += math.comb(d - 1, k)
        a[k + 1] += 3 * math.comb(d - 1, k)
    q = a.copy()
    q[d] -= 2
    first = a.copy()
    first[d] -= 1
    return q, first, a


def log_numerators(coefficients: list[int], count: int) -> list[int]:
    """Return L_n=n*[z^n]log(C(z)) for a polynomial C(0)=1."""
    degree = len(coefficients) - 1
    inverse = [0] * count
    inverse[0] = 1
    for n in range(1, count):
        inverse[n] = -sum(
            coefficients[k] * inverse[n - k]
            for k in range(1, min(degree, n) + 1)
        )
    result = [0] * count
    for n in range(1, count):
        result[n] = sum(
            k * coefficients[k] * inverse[n - k]
            for k in range(1, min(degree, n) + 1)
        )
    return result


def series(d: int, count: int) -> tuple[list[Fraction], list[Fraction]]:
    q, first, a = polynomial_coefficients(d)
    lq = log_numerators(q, count)
    lf = log_numerators(first, count)
    la = log_numerators(a, count)
    f = [Fraction(0)] * count
    g = [Fraction(0)] * count
    for n in range(1, count):
        f[n] = Fraction(lf[n] - lq[n], n)
        g[n] = Fraction(la[n] - lq[n], n)
    return f, g


def residue(value: Fraction, p: int) -> int:
    assert value.denominator % p != 0
    return value.numerator * pow(value.denominator, -1, p) % p


def lambda_01(z: mp.mpc) -> mp.mpf:
    z = mp.mpc(z)
    product = mp.ellipk(z) * mp.ellipk(1 - mp.conj(z))
    return mp.pi / (8 * abs(z * (1 - z)) * mp.re(product))


def pair_radius(a: complex, b: complex) -> mp.mpf:
    aa, bb = mp.mpc(a), mp.mpc(b)
    return abs(bb - aa) / lambda_01(-aa / (bb - aa))


def punctures(d: int) -> list[complex]:
    q, first, _ = polynomial_coefficients(d)
    result: list[complex] = []
    for coefficients in (q, first):
        for root in np.roots(coefficients[::-1]):
            if all(abs(root - previous) > 1e-7 for previous in result):
                result.append(complex(root))
    for root in (-1 + 0j, -1 / 3 + 0j):
        if all(abs(root - previous) > 1e-7 for previous in result):
            result.append(root)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, default=5)
    parser.add_argument("--terms", type=int, default=300)
    args = parser.parse_args()
    d, count = args.degree, args.terms + 1
    f, g = series(d, count)
    assert all(f[n] == 0 and g[n] == 0 for n in range(1, d))
    assert f[d] == 1 and g[d] == 2

    product = [Fraction(0)] * count
    denominator = 1
    for n in range(2 * d, count):
        product[n] = sum((f[k] * g[n - k] for k in range(1, n)), Fraction(0))
        denominator = math.lcm(denominator, product[n].denominator)
    print(f"d={d} log(D_N)/N={math.log(denominator)/args.terms:.12f}")
    print(f"expected product exponent={3/(2*d):.12f}")

    for p in (101, 103, 107, 109):
        needed = 2 * d * p
        ff, gg = series(d, needed + 1)
        one = sum(
            (ff[k] * gg[d * p + d - k] for k in range(1, d * p + d)),
            Fraction(0),
        )
        two = sum(
            (ff[k] * gg[2 * d * p - k] for k in range(1, 2 * d * p)),
            Fraction(0),
        )
        assert residue(p * one, p) == 4
        assert residue(p * p * two, p) == 2

    points = punctures(d)
    bounds = [
        (pair_radius(a, b), a, b) for a, b in itertools.combinations(points, 2)
    ]
    radius, a, b = min(bounds, key=lambda row: row[0])
    tau = mp.mpf(37) / (32 * d)
    print("distinct finite punctures:", len(points))
    print("minimum pair radius:", mp.nstr(radius, 15))
    print("minimum pair margin:", mp.nstr(mp.log(radius) - tau, 15))
    print("minimum pair:", a, b)


if __name__ == "__main__":
    main()
