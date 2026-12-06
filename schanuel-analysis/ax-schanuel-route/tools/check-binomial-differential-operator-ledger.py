#!/usr/bin/env python3
"""Exact denominator/content ledger for Note 1473.

The scan is deliberately finite evidence only.  All asymptotic statements in
the note are proved separately from the exact formulas checked here.
"""

from fractions import Fraction
from functools import reduce
import math


def lcm(a, b):
    return a // math.gcd(a, b) * b


def vp(n, p):
    n = abs(n)
    if n == 0:
        return math.inf
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def primes_upto(n):
    sieve = [True] * (n + 1)
    out = []
    for p in range(2, n + 1):
        if sieve[p]:
            out.append(p)
            for q in range(p * p, n + 1, p):
                sieve[q] = False
    return out


def truncated_q_coefficients(m, j, max_degree):
    """Coefficients of product_{0<=a<m,a!=j}(X+j-a), truncated."""
    coeff = [1] + [0] * max_degree
    degree = 0
    for a in range(m):
        if a == j:
            continue
        constant = j - a
        new = [0] * (max_degree + 1)
        for r in range(min(degree, max_degree) + 1):
            new[r] += constant * coeff[r]
            if r < max_degree:
                new[r + 1] += coeff[r]
        coeff = new
        degree = min(degree + 1, max_degree)
    return coeff


def window_entries(m, L):
    fact = math.factorial(m)
    entries = []
    for j in range(L + 1):
        coeff = truncated_q_coefficients(m, j, L - 1)
        for k in range(1, L + 1):
            raw = math.factorial(k) * coeff[k - 1]
            entries.append((j, k, raw, Fraction(raw, fact)))
    return entries


def integer_log(n):
    return math.log(abs(n))


def stats(m, L):
    fact = math.factorial(m)
    entries = window_entries(m, L)
    nonzero = [entry for entry in entries if entry[2] != 0]
    raw_content = reduce(math.gcd, (abs(entry[2]) for entry in nonzero))
    common_denominator = reduce(lcm, (entry[3].denominator for entry in nonzero), 1)
    common_from_content = fact // math.gcd(fact, raw_content)
    assert common_denominator == common_from_content

    cleared = [common_denominator * entry[3] for entry in nonzero]
    assert all(value.denominator == 1 for value in cleared)
    primitive_output_content = reduce(math.gcd, (abs(value.numerator) for value in cleared))
    assert primitive_output_content == 1

    max_den_entry = max(nonzero, key=lambda entry: entry[3].denominator)
    max_height_entry = max(
        nonzero,
        key=lambda entry: max(abs(entry[3].numerator), entry[3].denominator),
    )
    min_abs_entry = min(nonzero, key=lambda entry: abs(entry[3]))
    return {
        "log_qmax": math.log(max_den_entry[3].denominator),
        "qmax_arg": max_den_entry[:2],
        "log_Q": math.log(common_denominator),
        "log_hmax": math.log(
            max(abs(max_height_entry[3].numerator), max_height_entry[3].denominator)
        ),
        "hmax_arg": max_height_entry[:2],
        "Wmax": -math.log(abs(min_abs_entry[3].numerator))
        + math.log(min_abs_entry[3].denominator),
        "Wmax_arg": min_abs_entry[:2],
        "log_raw_content": math.log(raw_content),
    }


def check_window(m, L, check_padic=False):
    fact = math.factorial(m)
    entries = window_entries(m, L)
    Lambda = 1
    for a in range(1, m):
        Lambda = lcm(Lambda, a)

    # Exact root formula and the lcm denominator bound, entry by entry.
    for j, k, raw, value in entries:
        M = m * math.comb(m - 1, j)
        if k == 1:
            assert value == Fraction((-1) ** (m - 1 - j), M)
        if raw:
            assert value.denominator == fact // math.gcd(fact, abs(raw))
            assert (M * Lambda ** (k - 1)) % value.denominator == 0

            # Exact p-adic denominator formula.  This more expensive audit
            # is run on the displayed sample rows below; the rational and
            # divisibility identities are checked at every m.
            if check_padic:
                coeff = raw // math.factorial(k)
                for p in primes_upto(m):
                    exact = max(
                        0,
                        vp(fact, p) - vp(math.factorial(k), p) - vp(coeff, p),
                    )
                    assert vp(value.denominator, p) == exact

                    floor_log = 0
                    power = p
                    while power <= m - 1:
                        floor_log += 1
                        power *= p
                    upper = vp(M, p) + (k - 1) * floor_log
                    assert exact <= upper

    # Full common denominator: exact content identity, k=1 lower bound,
    # and the global lcm upper bound.
    nonzero = [entry for entry in entries if entry[2]]
    Q = reduce(lcm, (entry[3].denominator for entry in nonzero), 1)
    lower = reduce(lcm, (m * math.comb(m - 1, j) for j in range(L + 1)), 1)
    assert Q % lower == 0
    assert (lower * Lambda ** (L - 1)) % Q == 0

    # A nonzero rational output can never be smaller than the reciprocal
    # of its own primitive denominator.
    for _, _, _, value in nonzero:
        assert abs(value) >= Fraction(1, value.denominator)


# Exhaustive feasible scan requested in the note for L=5 and L=10.
for L, first_m in ((5, 20), (10, 20)):
    for m in range(first_m, 201):
        check_window(m, L, check_padic=m in (20, 40, 80, 120, 160, 200))

# A wider L=20 window is checked on the displayed m-grid.
for m in (40, 60, 80, 100, 120, 140, 160, 180, 200):
    check_window(m, 20, check_padic=m in (40, 80, 120, 160, 200))


# Exact tensor-product denominator law for cartesian windows.  Since every
# univariate window contains b_{m,0,1}=+/-1/m, its minimum p-adic valuation
# is never positive; hence no cross-coordinate cancellation reduces Q.
for (m1, L1), (m2, L2) in (((12, 3), (15, 4)), ((20, 5), (24, 3))):
    e1 = [e[3] for e in window_entries(m1, L1) if e[2]]
    e2 = [e[3] for e in window_entries(m2, L2) if e[2]]
    Q1 = reduce(lcm, (x.denominator for x in e1), 1)
    Q2 = reduce(lcm, (x.denominator for x in e2), 1)
    Qtensor = reduce(lcm, ((x * y).denominator for x in e1 for y in e2), 1)
    assert Qtensor == Q1 * Q2


print("m L log(q_max) log(Q_full) h_max W_max log(raw_content)")
for L, ms in ((5, (20, 40, 80, 120, 160, 200)),
              (10, (20, 40, 80, 120, 160, 200)),
              (20, (40, 80, 120, 160, 200))):
    for m in ms:
        s = stats(m, L)
        print(
            m,
            L,
            f"{s['log_qmax']:.3f}",
            f"{s['log_Q']:.3f}",
            f"{s['log_hmax']:.3f}",
            f"{s['Wmax']:.3f}",
            f"{s['log_raw_content']:.3f}",
        )

print("binomial differential-operator ledger checks passed")
