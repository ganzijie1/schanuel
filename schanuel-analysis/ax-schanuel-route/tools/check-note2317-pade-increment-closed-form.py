#!/usr/bin/env python3
"""Exact checks for the closed Padé-increment formula and Q recurrence."""

from fractions import Fraction
from functools import lru_cache
from math import comb


@lru_cache(None)
def harmonic(index):
    return sum((Fraction(1, k) for k in range(1, index+1)), Fraction())


def qpoly(base, order):
    return sum(comb(order, k)**2*base**k for k in range(order+1))


def projection(base, order):
    if order == 0:
        return Fraction()
    numerator = 2*sum(Fraction(comb(order, k)**2*base**k)
                      *(harmonic(k)-harmonic(order-k))
                      for k in range(order+1))
    return numerator/qpoly(base, order)


for base in range(2, 10):
    for order in range(1, 20):
        difference = projection(base, order)-projection(base, order-1)
        closed = Fraction(2*(base-1)**(2*order-1),
                          order*qpoly(base, order)*qpoly(base, order-1))
        assert difference == closed
        if order >= 2:
            recurrence_left = order*qpoly(base, order)
            recurrence_right = ((2*order-1)*(base+1)*qpoly(base, order-1)
                                -(order-1)*(base-1)**2*qpoly(base, order-2))
            assert recurrence_left == recurrence_right

print("note2317 closed Pade increments and Legendre recurrence verified")

