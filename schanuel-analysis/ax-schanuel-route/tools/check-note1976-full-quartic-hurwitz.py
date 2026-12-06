#!/usr/bin/env python3
"""Exact checks for Note 1976's full quartic Hurwitz gate."""

import importlib.util
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "note1975", HERE / "check-note1975-block-jacobi-gate.py")
NOTE1975 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(NOTE1975)


def quartic_data(n, K):
    J, _, _ = NOTE1975.recurrence(n, K, 4)
    C = sp.eye(4) - J / K
    z = sp.symbols("z")
    polynomial = sp.Poly(C.charpoly(z).as_expr(), z)
    coefficients = polynomial.all_coeffs()
    e1 = -coefficients[1]
    e2 = coefficients[2]
    e3 = -coefficients[3]
    e4 = coefficients[4]
    delta2 = sp.factor(e1 * e2 - e3)
    delta3 = sp.factor(e1 * e2 * e3 - e3**2 - e1**2 * e4)
    return C, tuple(map(sp.factor, (e1, e2, e3, e4, delta2, delta3)))


def check_exact_counterexample_and_global_gate():
    C, data = quartic_data(4, 4)
    lower = C[2:4, 2:4]
    assert sp.trace(lower) == sp.Rational(38919, 48880)
    assert lower.det() == -sp.Rational(727, 391040)

    expected = (
        sp.Rational(119, 80),
        sp.Rational(227, 320),
        sp.Rational(73, 640),
        sp.Rational(3, 640),
        sp.Rational(24093, 25600),
        sp.Rational(1588857, 16384000),
    )
    assert data == expected
    assert all(value > 0 for value in data)


def check_small_exact_grid():
    # This is evidence, not a universal proof.  Keep the range modest so
    # that the checker remains an inexpensive exact regression test.
    for n in range(4, 11):
        for K in range(n, n + 5):
            _, data = quartic_data(n, K)
            assert all(value > 0 for value in data), (n, K, data)


if __name__ == "__main__":
    check_exact_counterexample_and_global_gate()
    check_small_exact_grid()
    print("Note 1976 full quartic Hurwitz checks: PASS")
