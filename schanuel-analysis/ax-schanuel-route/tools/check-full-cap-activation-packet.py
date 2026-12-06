#!/usr/bin/env python3
"""Check the full (u,a,r,v) activation index on a fixed Newton diagonal."""

import argparse
import importlib.util
from functools import lru_cache
from math import factorial
from pathlib import Path


def load_ledger():
    path = Path(__file__).with_name("check-cross-depth-lift-ledger.py")
    spec = importlib.util.spec_from_file_location("cross_depth_ledger", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LEDGER = load_ledger()


def audit(s, prime, max_shift):
    D = 2 * s + 1
    B = s * s + 3 * s + 1
    types = tuple(
        (a, r, v)
        for a in range(D + 1)
        for r in range(a + 1)
        for v in range((D - a - r) // 2 + 1)
    )
    type_index = {kind: i for i, kind in enumerate(types)}

    @lru_cache(None)
    def newton(kind_index, deficit, degree):
        if degree < 0:
            return 0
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

    checked = 0
    zero_v0 = 0
    for m in range(D + 1):
        for kind_index, (a, r, v) in enumerate(types):
            if a + r + 2 * v > m:
                continue
            for u in range(min(B, max_shift + 1)):
                if v == 0:
                    if (u, a, r) == (0, m, 0):
                        assert newton(kind_index, m, 0) == 1
                    else:
                        # A v=0 source has d-k=a, so it is identically zero
                        # on weight m unless it is the unshifted anchor.
                        for q in range(max(0, u), max(0, u) + 4):
                            assert newton(kind_index, m + q, q - u) == 0
                        zero_v0 += 1
                    continue

                activation = m - a + r + 2 * u
                ell = m + u - a
                assert ell >= v
                expected = (
                    pow(2, r, prime)
                    * factorial(v)
                    * LEDGER.stirling2(ell, v)
                    * pow(factorial(ell), -1, prime)
                ) % prime
                assert expected

                # Every earlier Newton row on this weight diagonal vanishes.
                for q in range(u, activation):
                    assert newton(kind_index, m + q, q - u) == 0, (
                        s, m, u, (a, r, v), q
                    )

                actual = newton(kind_index, m + activation, activation - u)
                assert actual == expected, (
                    s, m, u, (a, r, v), activation, actual, expected
                )

                # The matching odd boundary row has the same first packet,
                # multiplied by -activation.
                previous = newton(
                    kind_index, m + activation - 1, activation - 1 - u
                )
                boundary = (previous - activation * actual) % prime
                assert previous == 0
                assert boundary == (-activation * expected) % prime
                checked += 1

    return {
        "s": s,
        "prime": prime,
        "D": D,
        "shifts_checked": min(B, max_shift + 1),
        "positive_hermite_packets": checked,
        "inactive_v0_checks": zero_v0,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=list(range(1, 7)))
    parser.add_argument("--max-shift", type=int, default=4)
    parser.add_argument(
        "--primes", nargs="*", type=int, default=[1_000_003, 1_000_033]
    )
    args = parser.parse_args()
    for prime in args.primes:
        for page in args.pages:
            print(audit(page, prime, args.max_shift), flush=True)
    print("PASS: full cap activation packet and odd-boundary leading vectors")
