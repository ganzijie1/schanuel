#!/usr/bin/env python3
"""Exact audits for Note 1898's degenerate Riordan Smith extremes."""

from math import comb, factorial

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def v2(n):
    n = abs(int(n))
    if n == 0:
        return 10**9
    out = 0
    while n % 2 == 0:
        n //= 2
        out += 1
    return out


def reduced_tail(D):
    return sp.Matrix(D, D, lambda i, j:
        0 if i > j else (-1)**(j-i) * 2**(D-1-(j-i))
        * comb(D, j-i))


def inverse_closed(D):
    return sp.Matrix(D, D, lambda i, j:
        0 if i > j else sp.Rational(comb(D+j-i-1, j-i),
                                    2**(D-1+j-i)))


def main():
    for D in range(1, 61):
        V = reduced_tail(D)
        W = inverse_closed(D)
        assert V * W == sp.eye(D)

        predicted_max = D-1 + v2(factorial(D-1))
        observed_max = max(
            max(0, -v2(value.p) + v2(value.q))
            for value in map(sp.Rational, W)
        )
        assert observed_max == predicted_max

        entry_gcd = abs(sp.gcd_list(list(V)))
        assert v2(entry_gcd) == v2(D)
        assert v2(V.det()) == D*(D-1)

    # Direct Smith audit in ranks where exact normal form is inexpensive.
    for D in range(1, 16):
        V = reduced_tail(D)
        S = smith_normal_form(V, domain=ZZ)
        invariants = [abs(int(S[i, i])) for i in range(D)]
        assert v2(invariants[0]) == v2(D)
        assert v2(invariants[-1]) == D-1 + v2(factorial(D-1))
        assert sum(v2(a) for a in invariants) == D*(D-1)

    print("Note 1898 degenerate Riordan Smith extremes: PASS")


if __name__ == "__main__":
    main()
