#!/usr/bin/env python3
"""Exact checks for Note 1952's last-gap sign change."""

from fractions import Fraction


def endpoint_ratio(scale, index):
    length = 59 * scale
    a_parameter = 66 * scale + 1
    return Fraction(
        2 * length - index,
        (a_parameter - index - 1) * (2 * length - index - 1),
    )


def terminal_block(scale, order, power):
    length = 59 * scale
    start = order - 1
    width = length - order
    coefficient = Fraction(1)
    total = Fraction(1)
    for f in range(width):
        coefficient *= -endpoint_ratio(scale, start + f)
        coefficient *= Fraction((order + f) ** 2, (f + 1) ** 2)
        next_f = f + 1
        power_factor = Fraction(width - next_f, width) ** power
        total += coefficient * power_factor
    return total


def main():
    values = [terminal_block(6, 24, power) for power in range(9)]
    assert Fraction(-13, 1000) < values[0] < Fraction(-12, 1000)
    assert all(value < 0 for value in values[:8])
    assert values[8] > 0
    print(float(values[0]))
    print("Note 1952 gap-block barrier checks: PASS")


if __name__ == "__main__":
    main()
