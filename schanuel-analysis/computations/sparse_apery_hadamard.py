"""Exact coefficient audit for the balanced sparse Apery-Hadamard family."""

from __future__ import annotations

import argparse
import math
from fractions import Fraction


def partial_limits(count: int) -> tuple[list[Fraction], list[Fraction]]:
    log_two = [Fraction(0)] * (count + 1)
    log_three = [Fraction(0)] * (count + 1)
    for m in range(1, count + 1):
        log_two[m] = log_two[m - 1] + Fraction(1, m * 2**m)
        log_three[m] = log_three[m - 1]
        if m % 2:
            log_three[m] += Fraction(2, m * 2**m)
    return log_two, log_three


def denominator_rate(degree: int, count: int) -> tuple[float, int]:
    a, b = partial_limits(count // degree)
    denominator = 1
    for n in range(count + 1):
        value = a[n // degree] * b[n // degree]
        denominator = math.lcm(denominator, value.denominator)
    return math.log(denominator) / count, denominator


def p_adic_order(number: int, prime: int) -> int:
    order = 0
    while number % prime == 0:
        order += 1
        number //= prime
    return order


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, default=5)
    parser.add_argument("--terms", type=int, default=550)
    args = parser.parse_args()
    rate, _ = denominator_rate(args.degree, args.terms)
    print(
        f"d={args.degree} N={args.terms} log(D_N)/N={rate:.12f} "
        f"expected-total={(2+2*math.log(2))/args.degree:.12f} "
        f"nonfixed-prime-type={2/args.degree:.12f}"
    )
    a, b = partial_limits(args.terms // args.degree)
    for prime in (101, 103, 107, 109):
        index = args.degree * prime
        if index > args.terms:
            continue
        value = a[prime] * b[prime]
        order = p_adic_order(value.denominator, prime)
        reduced = prime * prime * value
        residue = (
            reduced.numerator * pow(reduced.denominator, -1, prime)
        ) % prime
        print(f"p={prime} n={index} denominator-order={order} residue={residue}")
    print(f"conditional radius={2 ** (1/args.degree):.12f}")


if __name__ == "__main__":
    main()
