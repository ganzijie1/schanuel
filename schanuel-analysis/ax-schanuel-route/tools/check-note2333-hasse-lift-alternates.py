#!/usr/bin/env python3
"""Exact p-adic audit of the target Hasse combination on p-power levels."""


def scaled_q(numerator, denominator, maximum):
    # denominator^n Q_n(numerator/denominator), using the Legendre recurrence.
    values = [1, numerator+denominator]
    for order in range(2, maximum+1):
        value = ((2*order-1)*(numerator+denominator)*values[-1]
                 -(order-1)*(numerator-denominator)**2*values[-2])
        assert value % order == 0
        values.append(value//order)
    return values[:maximum+1]


def valuation(number, prime):
    result = 0
    while number and number % prime == 0:
        number //= prime
        result += 1
    return result


for prime, levels in ((7, 5), (11, 4), (31, 3), (59, 2), (79, 2), (83, 2)):
    maximum = (prime**levels-1)//2
    q13 = scaled_q(1, 3, maximum)
    q23 = scaled_q(2, 3, maximum)
    qm12 = scaled_q(-1, 2, maximum)
    q12 = scaled_q(1, 2, maximum)
    for level in range(1, levels+1):
        order = (prime**level-1)//2
        # Multiply the three-sheet combination by 6^order, a p-adic unit.
        orbit = (2**order*(q13[order]-q23[order])
                 +2*3**order*qm12[order])
        assert valuation(orbit, prime) == level % 2
        assert valuation(q12[order], prime) == (level+1)//2

print("note2333 target Hasse lift alternates and the CM lift has half-slope")

