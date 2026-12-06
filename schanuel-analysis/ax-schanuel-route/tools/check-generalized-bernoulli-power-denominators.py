#!/usr/bin/env python3
"""Audit the uniform denominator bound for (t/(exp(t)-1))^n."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import factorial, floor

from sympy import bernoulli, primerange


def coefficients(power: int, order: int):
    base = [Fraction(int(bernoulli(m).p), int(bernoulli(m).q) * factorial(m))
            for m in range(order + 1)]
    # SymPy uses B_1=+1/2, whereas t/(e^t-1) has B_1=-1/2.
    if order >= 1:
        base[1] = -base[1]
    result = [Fraction(0)] * (order + 1)
    result[0] = Fraction(1)
    for _ in range(power):
        result = [sum((result[j] * base[m-j] for j in range(m + 1)),
                      Fraction(0))
                  for m in range(order + 1)]
    return result


def denominator_bound(power: int, order: int):
    answer = factorial(order)
    for prime in primerange(2, order + 2):
        answer *= int(prime) ** min(power, floor(order / (int(prime) - 1)))
    return answer


def audit(max_power: int, order: int):
    reports = []
    for power in range(1, max_power + 1):
        values = coefficients(power, order)
        bound = denominator_bound(power, order)
        failures = [m for m, value in enumerate(values)
                    if bound % value.denominator]
        assert not failures, (power, failures)
        reports.append({
            "power": power,
            "order": order,
            "bound_bits": bound.bit_length(),
            "largest_actual_denominator_bits": max(
                value.denominator.bit_length() for value in values),
        })
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-power", type=int, default=12)
    parser.add_argument("--order", type=int, default=60)
    args = parser.parse_args()
    for report in audit(args.max_power, args.order):
        print(report)
    print("PASS: every generalized Bernoulli coefficient obeys the bound")
