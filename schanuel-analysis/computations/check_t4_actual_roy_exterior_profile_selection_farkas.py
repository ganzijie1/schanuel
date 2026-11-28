#!/usr/bin/env python3
"""Checks the actual-Roy exterior-profile selection/Farkas audit."""

from fractions import Fraction
from itertools import combinations
from math import log


Q = Fraction


def roy_margins(t0, t1, s0, s1, u):
    return {
        "1<s0": s0 - 1,
        "t0<s0": s0 - t0,
        "2t1<s0": s0 - 2 * t1,
        "1<2s1": 2 * s1 - 1,
        "t0<2s1": 2 * s1 - t0,
        "t1<s1": s1 - t1,
        "s0<u": u - s0,
        "s1+t1<u": u - s1 - t1,
        "2u<1+t0+t1": 1 + t0 + t1 - 2 * u,
    }


def check_roy_tuples():
    active = (Q(6, 5), Q(3, 5), Q(32, 25), Q(33, 50), Q(27, 20))
    optimized = (Q(6, 5), Q(2, 3), Q(41, 30), Q(41, 60), Q(11, 8))
    for values in (active, optimized):
        margins = roy_margins(*values)
        assert all(value > 0 for value in margins.values()), margins
        t0, t1, s0, _s1, u = values
        assert u > 1 and u > t0 and t1 < u / 2
        assert 2 * u - 1 > u


def check_farkas_certificate():
    # Coefficient vectors of (ell,u,rho) in the strict inequalities
    # ell-2u+1>0, u-ell>0, u-1>0.  Unit multipliers give 0>0.
    lhs_vectors = ((1, -2, 0), (-1, 1, 0), (0, 1, 0))
    constants = (1, 0, -1)
    assert tuple(sum(row[i] for row in lhs_vectors) for i in range(3)) == (0, 0, 0)
    assert sum(constants) == 0

    # Equivalent scalar implication: capacity and Roy force ell>u.
    for denominator in range(2, 41):
        for numerator in range(denominator + 1, 3 * denominator):
            u = Q(numerator, denominator)
            assert 2 * u - 1 > u


def profiles(ms, n):
    out = {}

    def visit(j, left, weight, delta):
        if j == len(ms):
            if left == 0:
                out[weight] = max(out.get(weight, -1), delta)
            return
        for c in range(min(ms[j], left) + 1):
            visit(j + 1, left - c, weight + j * c, delta + c * (ms[j] - c))

    visit(0, n, 0, 0)
    return out


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(1, total - parts + 2):
        for tail in compositions(total - first, parts - 1):
            yield (first,) + tail


def check_profile_floor():
    # Exhaust every ordered positive degree partition up to L=11.
    # M_profile >= n(L-n)+1; a single Jordan chain attains equality.
    for dimension in range(2, 12):
        for block_count in range(1, dimension + 1):
            for ms in compositions(dimension, block_count):
                for n in range(1, dimension):
                    order = sum(delta + 1 for delta in profiles(ms, n).values())
                    floor = n * (dimension - n) + 1
                    assert order >= floor, (ms, n, order, floor)
                    if block_count == 1:
                        assert order == floor


def saturated_chain_pairs(ms, n):
    # A concrete saturated path: move particles from right to left, one unit
    # at a time, until each reaches its terminal position.  Record
    # (block weight, internal rank).
    offsets = []
    for block, length in enumerate(ms):
        offsets.extend((block, q) for q in range(length))
    positions = list(range(n))
    pairs = []
    def record():
        occupation = [0] * len(ms)
        internal_sum = [0] * len(ms)
        for position in positions:
            block, q = offsets[position]
            occupation[block] += 1
            internal_sum[block] += q
        weight = sum(j * c for j, c in enumerate(occupation))
        minimum = sum(c * (c - 1) // 2 for c in occupation)
        rank = sum(internal_sum) - minimum
        delta = sum(c * (m - c) for c, m in zip(occupation, ms))
        assert 0 <= rank <= delta
        pairs.append((weight, rank))

    record()
    for i in range(n - 1, -1, -1):
        target = len(offsets) - n + i
        while positions[i] < target:
            positions[i] += 1
            record()
    return pairs


def check_saturated_chain_certificate():
    for ms in ((4,), (2, 2), (1, 3, 2), (2, 1, 3, 2)):
        dimension = sum(ms)
        for n in range(1, dimension):
            pairs = saturated_chain_pairs(ms, n)
            assert len(pairs) == n * (dimension - n) + 1
            assert len(set(pairs)) == len(pairs)


def restricted_sumset(support, n):
    return {sum(choice) for choice in combinations(support, n)}


def check_additive_minimality_samples():
    # Arithmetic progressions attain n(S-n)+1.  Sample separated/random-like
    # supports never do better in these exact comparisons.
    for size in range(3, 10):
        progression = tuple(range(size))
        separated = tuple(i * i + i for i in range(size))
        for n in range(1, size):
            minimum = n * (size - n) + 1
            assert len(restricted_sumset(progression, n)) == minimum
            assert len(restricted_sumset(separated, n)) >= minimum


def check_ledgers():
    ledgers = (
        # name, ell, u, rho; ell is the full coefficient exponent.
        ("active", Q(9, 5), Q(27, 20), Q(3, 5)),
        ("reoptimized", Q(28, 15), Q(11, 8), Q(2, 3)),
    )
    for _name, ell, u, rho in ledgers:
        assert ell > 2 * u - 1
        best_generic_exterior = ell + rho
        determinant_gain = u + rho
        assert best_generic_exterior > determinant_gain

    # Active narrow profile must still have ell>17/10.  Its best possible
    # generic exterior power exceeds u+rho before broad-mode costs are added.
    u, rho = Q(27, 20), Q(3, 5)
    ell_boundary = 2 * u - 1
    assert ell_boundary + rho > u + rho
    assert ell_boundary - u == u - 1 == Q(7, 20)


def check_contact_compatible_window():
    # Contact forces order comparable to nU/log N.  This is o(nU), but it
    # eventually exceeds every fixed-power target nU/N^epsilon.
    epsilon = 0.1
    for N in (10**3, 10**6, 10**12):
        assert 1 / log(N) < 1
    assert (10**100) ** epsilon > log(10**100)


def main():
    check_roy_tuples()
    check_farkas_certificate()
    check_profile_floor()
    check_saturated_chain_certificate()
    check_additive_minimality_samples()
    check_ledgers()
    check_contact_compatible_window()
    print("PASS: actual-Roy exterior-profile selection Farkas audit")


if __name__ == "__main__":
    main()
