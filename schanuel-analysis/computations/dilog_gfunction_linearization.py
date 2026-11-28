"""Exact diagnostics for a dilogarithmic G-function equal to log(2)*log(3)."""

import argparse
from fractions import Fraction
from math import gcd, lcm, log

import mpmath as mp


def coefficient(n: int) -> Fraction:
    numerator = 1 + 3**n - 8 * 2**n - 6 * (-4) ** n
    assert numerator % 2 == 0
    return Fraction(numerator // 2, n * n)


def common_denominator(order: int) -> int:
    value = 1
    for n in range(1, order + 1):
        value = lcm(value, coefficient(n).denominator)
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-order", type=int, default=500)
    args = parser.parse_args()
    mp.mp.dps = 80

    target = (
        -3 * mp.polylog(2, -1)
        - 4 * mp.polylog(2, mp.mpf(1) / 2)
        + mp.polylog(2, mp.mpf(1) / 4) / 2
        + mp.polylog(2, mp.mpf(3) / 4) / 2
    )
    print("identity error:", mp.nstr(target - mp.log(2) * mp.log(3), 8))

    for order in sorted({50, 100, 200, args.max_order}):
        if order > args.max_order:
            continue
        denominator = common_denominator(order)
        print(f"N={order:4d} log(D_N)/N={log(denominator)/order:.9f}")

    # For every prime p >= 5, Fermat gives numerator_p = 6 (mod p), so
    # the p^2 layer in the coefficient denominator survives.
    for prime in (5, 7, 11, 13, 17, 19, 23, 29):
        reduced_numerator = coefficient(prime).numerator
        assert gcd(reduced_numerator, prime) == 1

    hempel_constant = mp.gamma(mp.mpf(1) / 4) ** 4 / (4 * mp.pi**2)
    left_distance = mp.mpf(1) / 4
    right_distance = mp.mpf(1) / 3
    radius_upper = 2 * left_distance * (
        hempel_constant + mp.log(1 + right_distance / left_distance)
    )
    tau = mp.mpf(13) / 9
    print("Hempel radius upper:", mp.nstr(radius_upper, 15))
    print("log radius upper:   ", mp.nstr(mp.log(radius_upper), 15))
    print("tau(0,1,2):         ", mp.nstr(tau, 15))
    print("log(R)-tau upper:   ", mp.nstr(mp.log(radius_upper) - tau, 15))


if __name__ == "__main__":
    main()
