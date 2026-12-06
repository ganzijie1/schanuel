#!/usr/bin/env python3
"""Exact audit for Note 1977's rook-label stable model and its limitation."""

import importlib.util
from math import comb, factorial
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "note1974", HERE / "check-note1974-ray-contiguity-hurwitz.py")
NOTE1974 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(NOTE1974)


def matching_count(n, k):
    """Number of k-edge matchings in K_(n,n), equivalently rook placements."""
    return comb(n, k) ** 2 * factorial(k)


def falling(value, order):
    answer = 1
    for j in range(order):
        answer *= value - j
    return answer


def check_matching_label_count():
    for n in range(1, 12):
        for x in range(n, n + 8):
            for k in range(n + 1):
                assert (comb(n, k) ** 2 * falling(x, k)
                        == matching_count(n, k) * comb(x, k))


def check_deletion_and_scaled_variable_mixture():
    for x in range(2, 15):
        for k in range(x + 1):
            for a, b in [(1, 1), (2, 3), (26, 33), (7, 4)]:
                left = a * comb(x, k) + b * comb(x - 1, k)
                right = ((a + b) * comb(x - 1, k)
                         + a * (comb(x - 1, k - 1) if k else 0))
                assert left == right


def check_rayleigh_h2_decomposition():
    x, a, b, c, delta = sp.symbols("x a b c delta")
    mu0 = a
    mu1 = -x * b
    mu2 = -x * b + x * (x - 1) * c
    h2 = mu0 * mu2 - mu1 ** 2
    rewritten = -x * (b * (a + b) + (x - 1) * delta)
    assert sp.expand(h2.subs(c, (b ** 2 - delta) / a) - rewritten) == 0


def check_compound_lorentzian_failure():
    coefficients = NOTE1974.mixed_quartic_coefficients(5)
    values = [int(polynomial(0)) for polynomial in coefficients]
    content = 1728000000
    primitive = [value // content for value in values]
    assert primitive == [382625, 622950, 391195, 108606, 12456]

    c0, c1, c2, c3, c4 = primitive
    assert 3 * c1 ** 2 - 8 * c0 * c2 == -33247787500
    assert c3 * c2 - c4 * c1 == 34726658970
    assert (c3 * c2 * c1 - c4 * c1 ** 2 - c3 ** 2 * c0
            == 17119809609687000)


def audit():
    check_matching_label_count()
    check_deletion_and_scaled_variable_mixture()
    check_rayleigh_h2_decomposition()
    check_compound_lorentzian_failure()


if __name__ == "__main__":
    audit()
    print("Note 1977 rook-label stability audit: PASS")
