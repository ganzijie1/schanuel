#!/usr/bin/env python3
"""All-order local checks for the triangular source-jet pivot recursion."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BOUNDARY = load("check-general-stable-boundary-symbol.py", "tjp_boundary")
ACTUAL = load("check-actual-triangular-jet-modp.py", "tjp_actual")


def recursion(n):
    return ACTUAL.predicted_source_pivots(n)


def local_check(maximum, primes):
    reports = []
    previous = None
    for n in range(1, maximum+1):
        pivots = recursion(n)
        assert len(pivots) == n+(n+1)//2
        if previous is not None:
            if n % 2 == 1:
                k = (n-1)//2
                assert pivots == ([(1, k+2, 0, 0)] + previous
                                  + [(1, 0, 0, k)])
            else:
                k = n//2
                assert pivots == previous + [(1, 1, 0, k)]
        diagonal_values = {}
        for prime in primes:
            values = []
            for _u, a, r, v in pivots:
                assert r == 0
                degree = v
                deficit = a+2*v
                value = BOUNDARY.coefficient((a, 0, v), deficit,
                                             degree, prime)
                assert value == 1
                values.append(value)
            diagonal_values[prime] = values
        reports.append({
            "n": n,
            "shell_size": len(pivots),
            "triangle_prefix": pivots[:n],
            "half_suffix": pivots[n:],
            "local_diagonal_values": diagonal_values,
        })
        previous = pivots
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=20)
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    args = parser.parse_args()
    for report in local_check(args.maximum, args.primes):
        print(report)
    print("PASS: two-arm pivot recursion and all local diagonal coefficients")
