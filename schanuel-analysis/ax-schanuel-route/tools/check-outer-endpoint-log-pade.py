#!/usr/bin/env python3
"""Verify the closed log-Pade seed for every clean outer endpoint."""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py", "pade_coupled")
NEWTON = COUPLED.NEWTON


def pade_pair(m: int, n: int):
    H = [Fraction(comb(n, j) * comb(m, j), comb(m + n, j))
         for j in range(n + 1)]
    product = [Fraction(0) for _ in range(m + n + 2)]
    for j, value in enumerate(H):
        for k in range(1, len(product) - j):
            product[j + k] += value * Fraction((-1) ** (k + 1), k)
    C = [-product[k] for k in range(m + 1)]
    return C, H, product


def direct_row(L: int, k: int, C, H, stirling):
    value = Fraction(0)
    for u, coefficient in enumerate(C):
        value += coefficient * NEWTON.scaled_entry(
            k, k + L - 2, (L - 2, 0, u, 0), stirling
        )
    for u, coefficient in enumerate(H):
        value += coefficient * NEWTON.scaled_entry(
            k, k + L - 2, (L, 0, u, 1), stirling
        )
    return value


def audit(L: int, q: int):
    m, n = 2 * L, q - 2 * L - 1
    C, H, product = pade_pair(m, n)
    assert all(product[k] == 0 for k in range(m + 1, m + n + 1))
    epsilon = Fraction(
        (-1) ** (m + n + 2) * factorial(m) ** 2 * factorial(n) ** 2,
        factorial(m + n) * factorial(m + n + 1),
    )
    assert product[q] == epsilon

    stirling = NEWTON.stirling2_table(q)
    for k in range(2 * L + 1, q):
        # C cancels the product through degree m; the Pade equations cancel
        # the remaining shifted-edge coefficients through q-1.
        assert direct_row(L, k, C, H, stirling) == 0
    assert direct_row(L, q, C, H, stirling) == factorial(q) * epsilon
    return {"L": L, "q": q, "m": m, "n": n,
            "nonzero_scaled_pivot": str(factorial(q) * epsilon)}


if __name__ == "__main__":
    reports = []
    for degree in range(2, 13):
        for page in range(2 * degree + 2, 4 * degree):
            result = audit(degree, page)
            if page in (2 * degree + 2, 4 * degree - 1):
                reports.append(result)
    for report in reports:
        print(report)
    print("PASS: every clean outer endpoint has an explicit log-Pade seed")
