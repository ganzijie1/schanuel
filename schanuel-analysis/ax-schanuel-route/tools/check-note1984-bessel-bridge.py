#!/usr/bin/env python3
"""Exact symbolic audit of Note 1984."""

import sympy as sp


def check_quartic_bridge():
    x, A, D = sp.symbols("x A D", positive=True)
    G = -sp.sqrt(x) * D
    toeplitz = (4 * (sp.sqrt(x) * (A**2 + D**2) - A * D) ** 2 + D**4) / x**2
    hankel_from_toeplitz = sp.expand(x**6 * toeplitz)
    hankel_sos = sp.expand(
        x**2 * (4 * x * (x * A**2 + A * G + G**2) ** 2 + G**4)
    )
    assert sp.simplify(hankel_from_toeplitz - hankel_sos) == 0


def check_hook_reparametrization():
    # Check Delta(r)/prod(r!)=1/h_lambda for a finite exhaustive packet.
    from math import factorial

    def partitions(max_part, max_len):
        def rec(bound, left):
            yield ()
            if left:
                for first in range(1, bound + 1):
                    for tail in rec(first, left - 1):
                        yield (first,) + tail
        # rec is increasing in the wrong orientation; sort each tuple and
        # deduplicate to keep this audit elementary.
        seen = set()
        for raw in rec(max_part, max_len):
            lam = tuple(sorted(raw, reverse=True))
            if lam not in seen:
                seen.add(lam)
                yield lam

    def hook_product(lam):
        result = 1
        for i, row in enumerate(lam):
            for j in range(row):
                below = sum(1 for lower in lam[i + 1:] if lower > j)
                result *= row - j + below
        return result

    for d in range(1, 5):
        for lam0 in partitions(4, d):
            lam = lam0 + (0,) * (d - len(lam0))
            r = [a + lam[d - 1 - a] for a in range(d)]
            delta = 1
            for i in range(d):
                for j in range(i + 1, d):
                    delta *= r[j] - r[i]
            denominator = 1
            for value in r:
                denominator *= factorial(value)
            assert sp.Rational(delta, denominator) == sp.Rational(1, hook_product(lam0))


if __name__ == "__main__":
    check_quartic_bridge()
    check_hook_reparametrization()
    print("Note 1984 Bessel bridge audit: PASS")

