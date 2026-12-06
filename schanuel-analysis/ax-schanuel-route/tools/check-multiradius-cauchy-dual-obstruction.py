#!/usr/bin/env python3
"""Checks for Note 1436's multiradius Cauchy dual obstruction."""

from collections import defaultdict
from itertools import permutations
from math import comb, log
from random import Random


def triangle_rows(D):
    L = D + 1
    return sorted(i * L + j for i in range(D + 1) for j in range(D + 1 - i))


def smallest_lattice_points(T, N):
    """Return the N smallest (cost,a,k), with deterministic tie breaking."""
    def count(R):
        q = R // T
        return (q + 1) * (R + 1) - T * q * (q + 1) // 2

    lo, hi = -1, 1
    while count(hi) < N:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if count(mid) >= N:
            hi = mid
        else:
            lo = mid
    R = hi
    pts = [(T * a + k, a, k)
           for a in range(R // T + 1)
           for k in range(R - T * a + 1)]
    pts.sort()
    return pts[:N]


def group_data(T, rows, points):
    groups = defaultdict(list)
    for s, (cost, a, k) in zip(rows, points):
        assert s >= cost == a * T + k
        groups[a].append((s, k))
    return groups


def support_bruteforce(ks, lambdas):
    return min(sum(k * lam for k, lam in zip(p, lambdas))
               for p in permutations(ks))


def main():
    rng = Random(1436)

    ratios = {}
    tested_D = list(range(1, 101)) + [150, 200, 300, 500]
    for D in tested_D:
        T = D + 2
        rows = triangle_rows(D)
        N = len(rows)
        points = smallest_lattice_points(T, N)

        # Sorted dual certificate s_i >= d_i.
        assert all(s >= cost for s, (cost, _, _) in zip(rows, points))
        groups = group_data(T, rows, points)

        # It implies the common-group-radius inequalities S_a >= W_a.
        for a, values in groups.items():
            n = len(values)
            S_a = sum(s for s, _ in values)
            W_a = T * a * n + n * (n - 1) // 2
            assert sorted(k for _, k in values) == list(range(n))
            assert S_a >= W_a

        A = sum(a for _, a, _ in points)
        H = comb(D + 2, 3) * log(D + 1)
        ratios[D] = A * log(T) / H if H else 0.0

        # Brute-force the convex support function on small groups/small D.
        if D <= 12:
            for a, values in groups.items():
                if len(values) > 8:
                    continue
                lambdas = [rng.random() * 4 for _ in values]
                ks = list(range(len(values)))
                phi = support_bruteforce(ks, lambdas)
                fixed = sum(k * lam for (_, k), lam in zip(values, lambdas))
                extraction = sum((s - T * a) * lam
                                 for (s, _), lam in zip(values, lambdas))
                assert phi <= fixed + 1e-12
                assert fixed <= extraction + 1e-12

    # The optimistically granted tail-cofactor credit is o(H_D), with the
    # predicted inverse-square-root scale.
    sample = []
    for D in (20, 50, 100, 200, 500):
        sample.append((D, ratios[D]))
    scaled = [ratio * D ** 0.5 for D, ratio in sample]
    assert all(sample[i + 1][1] < sample[i][1] for i in range(len(sample) - 1))
    assert max(scaled) / min(scaled) < 1.35
    assert sample[-1][1] < 0.08

    print("PASS: multiradius alternant support-function obstruction")
    for D, ratio in sample:
        print(f"  D={D:3d}: A log(T)/H = {ratio:.6f}")


if __name__ == "__main__":
    main()
