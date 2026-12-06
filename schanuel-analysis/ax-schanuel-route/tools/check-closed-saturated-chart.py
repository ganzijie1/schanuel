#!/usr/bin/env python3
"""Audit the closed saturated chart and its filtered unimodularity."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "boundary_symbol", HERE / "check-general-stable-boundary-symbol.py")
assert SPEC is not None and SPEC.loader is not None
BOUNDARY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BOUNDARY)


def closed_chart(n: int):
    assert n % 2 == 1
    q = (n - 1) // 2
    return ({(a, 0) for a in range(n + 1)} |
            {(n-r, r) for r in range(1, q+1)} |
            {(n-r-1, r) for r in range(1, q+1)})


def polynomial(a: int, r: int, n: int, p):
    return sp.Poly(sp.expand((p-1)**(a+r) * (p+1)**r * p**(n-a)), p)


def audit(n: int):
    p = sp.symbols("p")
    s = (n-1)//2
    all_honest = [(a, r, v) for a in range(n+1) for r in range(a+1)
                  for v in range((n-a-r)//2+1)]
    honest = [(a, r, v) for a, r, v in all_honest if v == 0]
    greedy = {(a, r) for a, r, v in BOUNDARY.saturated_chart(s, all_honest)
              if v == 0}
    chart = closed_chart(n)
    assert greedy == chart

    ordered = ([(a, 0) for a in range(n, -1, -1)] +
               [pair for r in range(1, (n-1)//2+1)
                for pair in ((n-r, r), (n-r-1, r))])
    polys = [polynomial(a, r, n, p) for a, r in ordered]
    matrix = sp.Matrix(2*n, 2*n, lambda i, j:
                       polys[j].coeff_monomial(p**i))
    determinant = int(matrix.det())
    assert abs(determinant) == 1

    # Every decreasing-a prefix of the closed chart spans the corresponding
    # honest prefix.  This is the filtered saturation assertion (8).
    for A in range(n+1):
        honest_A = [polynomial(a, r, n, p) for a, r, _ in honest if a >= A]
        chart_A = [polynomial(a, r, n, p) for a, r in chart if a >= A]
        degree = 2*n-1
        H = sp.Matrix(degree+1, len(honest_A), lambda i, j:
                      honest_A[j].coeff_monomial(p**i))
        C = sp.Matrix(degree+1, len(chart_A), lambda i, j:
                      chart_A[j].coeff_monomial(p**i))
        assert H.rank() == C.rank() == len(chart_A)

    return {"n": n, "columns": 2*n, "determinant": determinant}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=13)
    args = parser.parse_args()
    for n in range(1, args.max_n+1, 2):
        print(audit(n), flush=True)
    print("PASS: closed chart, unimodularity, and every a-prefix agree")
