#!/usr/bin/env python3
"""Check the all-q triangular Stirling--Hermite packet."""

import argparse
import importlib.util
from functools import lru_cache
from math import comb, factorial
from pathlib import Path


def load_ledger():
    path = Path(__file__).with_name("check-cross-depth-lift-ledger.py")
    spec = importlib.util.spec_from_file_location("cross_depth_ledger", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LEDGER = load_ledger()


def negbin(a, beta):
    if beta == 0:
        return 1
    if a == 0:
        return 0
    return (-1) ** beta * comb(a + beta - 1, beta)


def closed_entry(m, q, n, prime):
    """Entry of H_(q,m+q) at (u,a,r,v)=(0,m-n,0,1)."""
    if n < 2 or n > m:
        return 0
    a = m - n
    answer = 0
    for ell in range(n, (q + n) // 2 + 1):
        beta = q + n - 2 * ell
        k = q + n - ell
        if beta < 0 or k > q:
            continue
        numerator = (
            negbin(a, beta)
            * factorial(k)
            * LEDGER.stirling1(q, k)
        )
        denominator = factorial(ell) * factorial(q)
        answer += numerator % prime * pow(denominator, -1, prime)
    return answer % prime


def audit(s, prime):
    D = 2 * s + 1
    types = tuple(
        (a, r, v)
        for a in range(D + 1)
        for r in range(a + 1)
        for v in range((D - a - r) // 2 + 1)
    )
    type_index = {kind: i for i, kind in enumerate(types)}

    @lru_cache(None)
    def newton(kind_index, deficit, degree):
        answer = 0
        for k in range(degree + 1):
            value = LEDGER.coefficient(types[kind_index], deficit, k, prime)
            answer += (
                value
                * factorial(k)
                * LEDGER.stirling1(degree, k)
                * pow(factorial(degree), -1, prime)
            )
        return answer % prime

    def actual_entry(m, q, n):
        return newton(type_index[(m - n, 0, 1)], m + q, q)

    reports = []
    for m in range(2, D + 1):
        matrix = []
        boundary = []
        for q in range(2, m + 1):
            row = []
            brow = []
            for n in range(2, m + 1):
                actual = actual_entry(m, q, n)
                closed = closed_entry(m, q, n, prime)
                assert actual == closed, (s, m, q, n, actual, closed)
                row.append(actual)
                previous = actual_entry(m, q - 1, n)
                brow.append((previous - q * actual) % prime)
            matrix.append(row)
            boundary.append(brow)

        for i in range(m - 1):
            for j in range(m - 1):
                if j > i:
                    assert matrix[i][j] == 0
                    assert boundary[i][j] == 0
            n = i + 2
            assert matrix[i][i] == pow(factorial(n), -1, prime)
            assert boundary[i][i] == -pow(factorial(n - 1), -1, prime) % prime

        det_a = 1
        det_b = 1
        for n in range(2, m + 1):
            det_a = det_a * pow(factorial(n), -1, prime) % prime
            det_b = det_b * (-pow(factorial(n - 1), -1, prime)) % prime
        reports.append((m, det_a, det_b))

    return {
        "s": s,
        "prime": prime,
        "D": D,
        "largest_packet": D - 1,
        "last_determinants": reports[-1] if reports else None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=list(range(1, 9)))
    parser.add_argument(
        "--primes", nargs="*", type=int, default=[1_000_003, 1_000_033]
    )
    args = parser.parse_args()
    for prime in args.primes:
        for page in args.pages:
            print(audit(page, prime), flush=True)
    print("PASS: all-q Stirling--Hermite packet and odd-boundary pivots")
