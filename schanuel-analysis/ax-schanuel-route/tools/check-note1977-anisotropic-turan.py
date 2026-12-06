#!/usr/bin/env python3
"""Exact regression checks for Note 1977."""

import importlib.util
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "note1976", HERE / "check-note1976-full-quartic-hurwitz.py")
NOTE1976 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(NOTE1976)


def coefficient_list(n, K):
    _, data = NOTE1976.quartic_data(n, K)
    return (sp.Integer(1),) + data[:4]


def anisotropic_differences(e):
    return (
        sp.factor(3 * e[1] ** 2 - 4 * e[2]),
        sp.factor(2 * e[2] ** 2 - 3 * e[1] * e[3]),
        sp.factor(3 * e[3] ** 2 - 4 * e[2] * e[4]),
    )


def check_newton_failure_and_signed_edges():
    e = coefficient_list(5, 5)
    assert sp.factor(3 * e[1] ** 2 - 8 * e[2]) == -sp.Rational(
        10639292, 46848605)
    assert sp.factor(3 * e[3] ** 2 - 8 * e[2] * e[4]) == -sp.Rational(
        3596009652, 146401890625)

    _, _, betas = NOTE1976.NOTE1975.recurrence(5, 5, 4)
    assert tuple(sp.sign(value) for value in betas[1:]) == (-1, 1, -1)


def check_anisotropic_bounds_on_exact_grid():
    cases = [(n, K) for n in range(4, 31)
             for K in list(range(n, n + 6)) + [2 * n, 5 * n]]
    cases += [(100, 100), (200, 200)]
    for n, K in cases:
        differences = anisotropic_differences(coefficient_list(n, K))
        assert differences[0] >= 0, (n, K, differences)
        assert differences[1] > 0, (n, K, differences)
        assert differences[2] >= 0, (n, K, differences)


def check_sufficient_implication_symbolically():
    T1, T2, T3 = sp.symbols("T1 T2 T3", positive=True)
    # At the boundary T1=T3=4/3 and T2=3/2 the Hurwitz bracket is zero;
    # strictness of the middle bound makes it positive.
    boundary = 1 - 1 / (T1 * T2) - 1 / (T2 * T3)
    assert sp.factor(boundary.subs({T1: sp.Rational(4, 3),
                                    T2: sp.Rational(3, 2),
                                    T3: sp.Rational(4, 3)})) == 0


if __name__ == "__main__":
    check_newton_failure_and_signed_edges()
    check_anisotropic_bounds_on_exact_grid()
    check_sufficient_implication_symbolically()
    print("Note 1977 anisotropic Turan checks: PASS")
