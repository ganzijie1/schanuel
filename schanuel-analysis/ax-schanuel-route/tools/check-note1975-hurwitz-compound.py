#!/usr/bin/env python3
"""Exact checks for Note 1975's Hurwitz-resultant-Schur identities."""

import importlib.util
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "note1974", HERE / "check-note1974-ray-contiguity-hurwitz.py")
NOTE1974 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(NOTE1974)


def check_symbolic_hurwitz_and_resultant_identities():
    c0, c1, c2, c3, c4, y = sp.symbols("c0 c1 c2 c3 c4 y")
    delta2 = c3 * c2 - c4 * c1
    delta3 = c3 * c2 * c1 - c4 * c1 ** 2 - c3 ** 2 * c0

    hurwitz2 = sp.Matrix([[c3, c1], [c4, c2]]).det()
    hurwitz3 = sp.Matrix([
        [c3, c1, 0],
        [c4, c2, c0],
        [0, c3, c1],
    ]).det()
    assert sp.expand(hurwitz2 - delta2) == 0
    assert sp.expand(hurwitz3 - delta3) == 0

    even = c0 + c2 * y + c4 * y ** 2
    odd = c1 + c3 * y
    assert sp.expand(sp.resultant(even, odd, y) + delta3) == 0
    first_reduction = c3 * even - c4 * y * odd
    assert sp.expand(first_reduction - (c3 * c0 + delta2 * y)) == 0


def check_schur_compound_identities():
    e1, e2, e3, e4, c0 = sp.symbols("e1 e2 e3 e4 c0")
    schur_221 = sp.Matrix([[e3, e4], [e1, e2]]).det()
    schur_321 = sp.Matrix([
        [e3, e4, 0],
        [e1, e2, e3],
        [0, 1, e1],
    ]).det()
    c1, c2, c3, c4 = (c0 * e1, c0 * e2, c0 * e3, c0 * e4)
    delta2 = c3 * c2 - c4 * c1
    delta3 = c3 * c2 * c1 - c4 * c1 ** 2 - c3 ** 2 * c0
    assert sp.expand(delta2 - c0 ** 2 * schur_221) == 0
    assert sp.expand(delta3 - c0 ** 3 * schur_321) == 0


def check_positive_coefficients_and_forward_differences():
    previous = None
    for n in range(4, 101):
        coefficients = NOTE1974.mixed_quartic_coefficients(n)
        c0, c1, c2, c3, c4 = coefficients
        delta2 = c3 * c2 - c4 * c1
        delta3 = c3 * c2 * c1 - c4 * c1 * c1 - c3 * c3 * c0

        assert all(NOTE1974.strictly_coefficient_positive(p)
                   for p in coefficients)
        assert NOTE1974.strictly_coefficient_positive(delta2)
        assert NOTE1974.strictly_coefficient_positive(delta3)

        if previous is not None:
            assert all(NOTE1974.strictly_coefficient_positive(
                coefficients[j] - previous[j]) for j in range(5))
        previous = coefficients


def audit():
    check_symbolic_hurwitz_and_resultant_identities()
    check_schur_compound_identities()
    check_positive_coefficients_and_forward_differences()


if __name__ == "__main__":
    audit()
    print("Note 1975 Hurwitz-compound audit: PASS")
