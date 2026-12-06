#!/usr/bin/env python3
"""Finite subterminal Smith-slope audit for the restricted logarithmic toy.

With ``--full``, for D=4,...,8 and T=tau_D-r this computes the saturated coefficient
lattice K_{D,T}, the next raw homogeneous jet on it, and the full Smith
slopes both before and after Hasse normalization.  This is finite evidence,
not an all-D theorem.  The default D=4,...,7 run is a quicker regression;
``--degrees`` selects any subset of the audited range.
"""

import argparse
from fractions import Fraction
from math import comb, factorial, gcd, log

from flint import fmpz_mat
from sympy import factorint


def lcm(a, b):
    return a // gcd(a, b) * b


def monomials_abc(D):
    return [(i, j, d - i - j)
            for d in range(D + 1)
            for i in range(d + 1)
            for j in range(d - i + 1)]


def log_powers(D, cutoff):
    L = [Fraction(0) for _ in range(cutoff)]
    for q in range(1, cutoff):
        L[q] = Fraction((-1) ** (q + 1), q)
    powers = [[Fraction(0) for _ in range(cutoff)] for _ in range(D + 1)]
    powers[0][0] = Fraction(1)
    for p in range(1, D + 1):
        for old_degree, old_coeff in enumerate(powers[p - 1]):
            if not old_coeff:
                continue
            for q in range(1, cutoff - old_degree):
                powers[p][old_degree + q] += old_coeff * L[q]
    return powers


def rational_jet_rows(D, cutoff):
    source = monomials_abc(D)
    lp = log_powers(D, cutoff)
    rows = []
    for total in range(cutoff):
        for ub in range(total + 1):
            vc = total - ub
            row = []
            for i, j, k in source:
                value = Fraction(0)
                for rr in range(i + 1):
                    db, dc = ub - j, vc - k
                    if db >= 0 and dc >= 0:
                        value += (Fraction(comb(i, rr) * (-1) ** (i - rr))
                                  * lp[i - rr][db] * lp[rr][dc])
                row.append(value)
            rows.append(row)
    return source, rows


def primitive_integer_rows(qrows):
    ans = []
    for row in qrows:
        denominator = 1
        for x in row:
            denominator = lcm(denominator, x.denominator)
        integers = [x.numerator * (denominator // x.denominator) for x in row]
        content = 0
        for x in integers:
            content = gcd(content, abs(x))
        ans.append([x // max(content, 1) for x in integers])
    return ans


def matrix_prefix(rows, T):
    return fmpz_mat(rows[:comb(T + 1, 2)])


def saturated_kernel(A):
    rank = A.rank()
    H, U = A.transpose().hnf(transform=True)
    basis = fmpz_mat([[U[i, j] for j in range(U.ncols())]
                      for i in range(rank, U.nrows())])
    assert basis.nrows() == A.ncols() - rank
    assert A * basis.transpose() == fmpz_mat(A.nrows(), basis.nrows())
    return basis


def nonzero_smith_invariants(M):
    rank = M.rank()
    S = M.snf()
    values = [abs(int(S[i, i])) for i in range(rank)]
    assert values and all(values[i + 1] % values[i] == 0
                          for i in range(len(values) - 1))
    return values


def determinantal_divisors(invariants):
    out, value = [], 1
    for x in invariants:
        value *= x
        out.append(value)
    return out


def valuation(n, p):
    value = 0
    while n % p == 0 and n:
        value += 1
        n //= p
    return value


def slope_ledger(invariant, scale, D):
    """Log numerator/cost of invariant/scale, split at p>D."""
    primes = set(factorint(invariant)) | set(factorint(scale))
    pos = neg = pos_large = neg_large = 0.0
    large_vector = []
    for p in sorted(primes):
        v = valuation(invariant, p) - valuation(scale, p)
        if v > 0:
            pos += v * log(p)
            if p > D:
                pos_large += v * log(p)
        elif v < 0:
            neg += -v * log(p)
            if p > D:
                neg_large += -v * log(p)
        if p > D and v:
            large_vector.append((p, v))
    return pos, neg, pos_large, neg_large, large_vector


parser = argparse.ArgumentParser()
parser.add_argument(
    "--degrees", nargs="+", type=int, default=[4, 5, 6, 7],
    help="degrees to audit (default: the quick D=4..7 regression)")
parser.add_argument(
    "--full", action="store_true",
    help="audit the full D=4..8 table from Note 1481 (several minutes)")
args = parser.parse_args()
D_VALUES = list(range(4, 9)) if args.full else args.degrees
assert D_VALUES and all(4 <= D <= 8 for D in D_VALUES)

records = []
for D in D_VALUES:
    tau = ((D + 2) ** 2) // 4
    source, qrows = rational_jet_rows(D, tau + 2)
    irows = primitive_integer_rows(qrows)
    N = len(source)
    for r in range(0, min(D, 6) + 1):
        T = tau - r
        A = matrix_prefix(irows, T)
        basis = saturated_kernel(A)
        kernel_rank = basis.nrows()
        assert kernel_rank == N - A.rank() and kernel_rank > 0

        # Degree-T leading homogeneous jet.  The target coordinate change has
        # identity linear part.  Multiplication by u!(T-u)! gives raw mixed
        # derivatives in the original exponential derivations.
        first = comb(T + 1, 2)
        degree_qrows = qrows[first:first + T + 1]
        raw_rows = []
        for u, row in enumerate(degree_qrows):
            raw = [x * factorial(u) * factorial(T - u) for x in row]
            assert all(x.denominator == 1 for x in raw)
            raw_rows.append([x.numerator for x in raw])
        raw_map = fmpz_mat(raw_rows) * basis.transpose()
        image_rank = raw_map.rank()
        # The next filtration quotient has this exact rank.
        assert image_rank == matrix_prefix(irows, T + 1).rank() - A.rank()

        raw_smith = nonzero_smith_invariants(raw_map)
        raw_deltas = determinantal_divisors(raw_smith)

        # Hasse = diag(binomial(T,u))*raw/T!, so the numerator matrix below
        # is integral and every rational Smith slope is hasse_smith[i]/T!.
        hasse_num = fmpz_mat([[comb(T, u) * int(raw_map[u, j])
                               for j in range(raw_map.ncols())]
                              for u in range(T + 1)])
        hasse_smith = nonzero_smith_invariants(hasse_num)
        hasse_deltas = determinantal_divisors(hasse_smith)
        assert len(hasse_smith) == image_rank
        scale = factorial(T)
        ledgers = [slope_ledger(x, scale, D) for x in hasse_smith]

        reduced = basis.lll()
        lll_height = max(abs(int(reduced[i, j]))
                         for i in range(reduced.nrows())
                         for j in range(reduced.ncols()))
        records.append({
            "D": D, "r": r, "T": T, "kernel_rank": kernel_rank,
            "image_rank": image_rank, "raw_smith": raw_smith,
            "raw_deltas": raw_deltas, "hasse_smith": hasse_smith,
            "hasse_deltas": hasse_deltas,
            "slopes": [log(x) - log(scale) for x in hasse_smith],
            "ledgers": ledgers,
            "lll_log_height": log(max(lll_height, 1)),
            "raw_primes": sorted({p for x in raw_smith for p in factorint(x)}),
        })


print("subterminal restricted-jet Smith slope audit: passed")
print("D r T  ker im  logH(LLL)  normalized log Smith slopes")
for z in records:
    print(f"{z['D']} {z['r']} {z['T']:2d} {z['kernel_rank']:4d} "
          f"{z['image_rank']:2d} {z['lll_log_height']:10.3f}  "
          + " ".join(f"{x:+.3f}" for x in z["slopes"]))
print("large-prime (p>D) normalized valuation vectors, one per Smith slope")
for z in records:
    vectors = [ledger[4] for ledger in z["ledgers"]]
    print(f"D={z['D']} r={z['r']} T={z['T']}: {vectors}")
print("exact raw and Hasse-numerator Smith invariants")
for z in records:
    print(f"D={z['D']} r={z['r']} T={z['T']} "
          f"raw={z['raw_smith']} hasse_num={z['hasse_smith']}")


# Regression checks encode only the finite verdict needed by Note 1481.
assert len(records) == sum(min(D, 6) + 1 for D in D_VALUES)
assert all(len(z["slopes"]) == z["image_rank"] for z in records)
if any(D <= 6 for D in D_VALUES):
    assert any(any(x > 0 for x in z["slopes"]) for z in records), \
        "the audit must retain, rather than average away, positive middle slopes"
# This is the stronger empirical finding: the *raw* adjacent quotient is
# D-smooth at every tested cutoff.  Hasse numerator matrices can acquire
# larger primes from binomial(T,u), but after division by T! all p>D
# valuations are nonpositive.
assert all(all(p <= z["D"] for p in z["raw_primes"]) for z in records)
assert all(all(ledger[2] == 0.0 for ledger in z["ledgers"])
           for z in records)
assert all(sum(z["slopes"]) < 0 for z in records), \
    "every full adjacent Fitting determinant remains a normalized cost"
print("all raw Smith layers are D-smooth: passed")
print("all normalized p>D Smith slopes are nonpositive: passed")
print("all top exterior normalized degrees are negative: passed")
print("all finite regression checks: passed")
