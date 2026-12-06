#!/usr/bin/env python3
"""Audit the integral Newton/Gröbner proof of Note 1483.

The exact recursion is checked through a configurable degree.  A smaller
finite range also compares the resulting Hilbert layers with direct ranks
of the Hasse evaluation matrix modulo the most dangerous prime just above
D and one large prime.  These finite checks are audits, not the proof.
"""

from argparse import ArgumentParser
from fractions import Fraction
from math import comb, floor

from sympy import nextprime


def mul(a, b):
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def add_scaled(a, b, scalar):
    out = a[:] + [Fraction(0)] * max(0, len(b) - len(a))
    for i, x in enumerate(b):
        out[i] += scalar * x
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def monic_remainder(a, q):
    out = a[:]
    while len(out) >= len(q):
        lead = out[-1]
        shift = len(out) - len(q)
        for i, x in enumerate(q):
            out[i + shift] -= lead * x
        while len(out) > 1 and out[-1] == 0:
            out.pop()
    return out


def q_polynomial(D, s):
    q = [Fraction(1)]
    for k in range(s + 1):
        for _ in range(D - s + 1):
            q = mul(q, [Fraction(-k), Fraction(1)])
    return q


def central_order(D):
    if D % 2 == 0:
        d = D // 2
        ans = [d]
        for j in range(1, d + 1):
            ans += [d - j, d + j]
        return ans
    d = (D - 1) // 2
    ans = []
    for j in range(d + 1):
        ans += [d - j, d + 1 + j]
    return ans


def newton_value(order, q, w):
    value = 1
    for ell in range(q):
        value *= order[w] - order[ell]
    return value


def audit_newton_relations(D):
    order = central_order(D)
    assert sorted(order) == list(range(D + 1))
    qs = [q_polynomial(D, s) for s in range(D + 1)]
    lam = [len(qs[s]) - 1 for s in order]
    assert all(lam[i] >= lam[i + 1] for i in range(D))
    for v in range(D + 1):
        for w in range(v + 1, D + 1):
            assert lam[w] + w - 1 <= lam[v] + v

        coeffs = {v: qs[order[v]]}
        for w in range(v + 1, D + 1):
            value = [Fraction(0)]
            for q in range(v, w):
                value = add_scaled(
                    value, coeffs[q], Fraction(newton_value(order, q, w))
                )
            remainder = monic_remainder(value, qs[order[w]])
            denominator = newton_value(order, w, w)
            assert denominator != 0
            coeffs[w] = [-x / denominator for x in remainder]
            assert len(coeffs[w]) - 1 < lam[w]
            assert len(coeffs[w]) - 1 + w <= lam[v] + v

        # Every completed relation vanishes modulo the appropriate Q_s.
        for u in range(D + 1):
            value = [Fraction(0)]
            for q in range(v, D + 1):
                value = add_scaled(
                    value, coeffs[q], Fraction(newton_value(order, q, u))
                )
            assert monic_remainder(value, qs[order[u]]) == [0]
    return lam


def insert_column(value, basis, p):
    for pivot in sorted(basis):
        if value[pivot]:
            scalar = value[pivot]
            value = [
                (x - scalar * y) % p for x, y in zip(value, basis[pivot])
            ]
    for pivot, x in enumerate(value):
        if x:
            inv = pow(x, p - 2, p)
            basis[pivot] = [(inv * z) % p for z in value]
            return 1
    return 0


def direct_layers(D, p):
    tau = floor((D + 2) ** 2 / 4)
    basis, layers = {}, []
    for degree in range(tau + 1):
        increment = 0
        for s_degree in range(degree + 1):
            k_degree = degree - s_degree
            column = []
            for s in range(D + 1):
                s_value = pow(s, s_degree, p)
                for k in range(s + 1):
                    for h in range(D - s + 1):
                        value = 0
                        if h <= k_degree:
                            value = (
                                comb(k_degree, h)
                                * pow(k, k_degree - h, p)
                                * s_value
                            ) % p
                        column.append(value)
            increment += insert_column(column, basis, p)
        layers.append(increment)
    return layers


def predicted_layers(lam):
    tau = max(v + width - 1 for v, width in enumerate(lam))
    return [
        sum(v <= degree < v + width for v, width in enumerate(lam))
        for degree in range(tau + 1)
    ]


def main():
    parser = ArgumentParser()
    parser.add_argument("--exact-through", type=int, default=14)
    parser.add_argument("--rank-through", type=int, default=8)
    args = parser.parse_args()
    for D in range(1, args.exact_through + 1):
        lam = audit_newton_relations(D)
        assert sum(lam) == comb(D + 3, 3)
        if D <= args.rank_through:
            expected = predicted_layers(lam)
            primes = (int(nextprime(D)), 1_000_000_007)
            for p in primes:
                assert direct_layers(D, p) == expected, (D, p)
        print(
            f"D={D:2d} length={sum(lam):4d} "
            f"tau={max(v+w-1 for v,w in enumerate(lam)):3d} accepted"
        )
    print(
        "PASS: integral Newton border relations, degree control, ideal "
        "membership, and finite modular cutoff ranks"
    )


if __name__ == "__main__":
    main()
