#!/usr/bin/env python3
"""Check resultant certificates for cross-base Legendre gcds."""

from math import comb, gcd

import sympy as sp

x = sp.symbols("x")


def qpoly(order, argument):
    return sum(comb(order, k)**2*argument**k for k in range(order+1))


for left in range(1, 8):
    for right in range(1, 8):
        resultant = abs(int(sp.resultant(qpoly(left, x),
                                         qpoly(right, x+1), x)))
        common = gcd(int(qpoly(left, 2)), int(qpoly(right, 3)))
        assert resultant % common == 0

# The first polynomial x+1 has no common root with Q_n(x+1), since Q_n(0)=1.
assert all(abs(int(sp.resultant(qpoly(1, x), qpoly(n, x+1), x))) == 1
           for n in range(1, 15))

print("note2321 shifted Legendre resultant certificates verified")

