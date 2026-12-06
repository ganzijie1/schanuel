#!/usr/bin/env python3
"""Exact structural checks for Note 1894."""

import importlib.util
from math import factorial
from pathlib import Path

import mpmath as mp
import sympy as sp


source = Path(__file__).resolve().parent / "explore-proportional-laguerre-overlap.py"
spec = importlib.util.spec_from_file_location("overlap1894", source)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)


def principal_content(n: int) -> int:
    return int(sp.prod(factorial(j//2)**2 for j in range(n)))


def main() -> None:
    for n in range(2, 11):
        f_n = int(sp.prod(factorial(j)**2 for j in range(n)))
        for q in range(n):
            reduced, content = module.polynomial_content(n, q)
            assert reduced.degree() == n-q
            assert all(value.q == 1 for value in reduced.all_coeffs())
            assert content > 0
        assert module.polynomial_content(n, n-1)[1] == f_n
        assert module.polynomial_content(n, 0)[1] == principal_content(n)

    mp.mp.dps = 120
    for n, r in ((8, 2), (8, 4), (10, 5), (12, 9)):
        q = n-r
        _, content = module.polynomial_content(n, q)
        logabs, _ = module.logabs_determinant(n, q, mp.e+mp.pi)
        energy = (logabs-q*mp.log(mp.e+mp.pi)-mp.log(content))/(n*n)
        assert energy > 0

    print("Note 1894 proportional Laguerre overlap ledgers: PASS")


if __name__ == "__main__":
    main()
