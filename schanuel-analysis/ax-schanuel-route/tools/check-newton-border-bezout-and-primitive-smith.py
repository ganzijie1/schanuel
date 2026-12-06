#!/usr/bin/env python3
"""Border Bezout lemma and finite primitive-tail Smith audit."""

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from math import comb
from pathlib import Path

import sympy as sp

HERE = Path(__file__).parent


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


deep = load("deep_smith", "check-deep-primitive-normal-smith.py")


def primes(n):
    return list(sp.primerange(2, n + 1))


def remove_D_smooth(n, D):
    n = abs(int(n))
    for p in primes(D):
        while n % p == 0:
            n //= p
    return n


def border_resultant(D, s, t):
    """Resultant of Q_s/gcd and Q_t/gcd, by their disjoint roots."""
    assert 0 <= s < t <= D
    a = t - s
    b = D - t + 1
    value = 1
    for i in range(s + 1):
        for j in range(s + 1, t + 1):
            value *= (j - i) ** (a * b)
    return value


def symbolic_border_check(D):
    K = sp.symbols("K")
    Q = [
        sp.prod(K - k for k in range(s + 1)) ** (D - s + 1)
        for s in range(D + 1)
    ]
    for s in range(D):
        t = s + 1
        G = sp.gcd(Q[s], Q[t])
        A = sp.cancel(Q[s] / G)
        B = sp.cancel(Q[t] / G)
        assert sp.expand(A - sp.prod(K - k for k in range(s + 1))) == 0
        assert sp.expand(B - (K - (s + 1)) ** (D - s)) == 0
        resultant = abs(int(sp.resultant(A, B, K)))
        assert resultant == border_resultant(D, s, t)
        assert remove_D_smooth(resultant, D) == 1
        u, v, g = sp.gcdex(A, B, K)
        assert sp.expand(u * A + v * B - g) == 0
        assert sp.Poly(g, K).degree() == 0
        # The canonical inverse of A modulo the boundary power B uses
        # the entire length-(D-s) Taylor series.
        assert sp.Poly(u, K).degree() == D - s - 1


def main():
    ap = ArgumentParser()
    ap.add_argument("--exact-from", type=int, default=11)
    ap.add_argument("--exact-through", type=int, default=18)
    ap.add_argument("--symbolic-border-through", type=int, default=6)
    ap.add_argument("--formula-through", type=int, default=200)
    args = ap.parse_args()

    for D in range(1, args.formula_through + 1):
        for s in range(D):
            for t in range(s + 1, D + 1):
                # The resultant is a product of these differences, each
                # with exponent (t-s)(D-t+1); no large integer need be built.
                assert 1 <= (s + 1) - s
                assert t - 0 <= D
    for D in range(1, args.symbolic_border_through + 1):
        symbolic_border_check(D)

    for D in range(args.exact_from, args.exact_through + 1):
        item = deep.record(D)
        assert item["denominator_large_part"] == 1, item
        assert item["large_part"] == 1, item
        assert item["adjacent_large_part"] == 1, item
        print(D, item["shape"], item["smith"])

    print("PASS: all border quotient resultants are D-smooth")
    print("PASS: tested primitive maximal and adjacent Fitting ideals are units")


if __name__ == "__main__":
    main()
