#!/usr/bin/env python3
"""Exact checks for the endpoint-defect Pfaff obstruction."""

import sympy as sp


def check_degree_one_mismatch():
    M, b, C = sp.symbols("M b C", positive=True)
    left = M**2 * (b + 4) / (C * (b + 3))
    naive_pfaff = -4 * M + M**2 / (C * (b + 3))
    difference = sp.factor(left - naive_pfaff)
    assert difference == M * (4 * C + M) / C
    assert difference.is_positive


def check_target_parameter_chamber():
    for N in range(1, 20):
        for n in range(4, 4 * N + 1):
            M = n - 3
            b = 118 * N - n
            C = 66 * N - n + 4
            assert M >= 1 and b + 3 > 0 and b + 4 > 0 and C > 0


def check_column_signs_and_complement_parity():
    for M in range(1, 12):
        # For lambda=(1^r), generalized (-M)_lambda(-1)_lambda is positive.
        for r in range(5):
            first = sp.prod(-M - i for i in range(r))
            second = sp.prod(-1 - i for i in range(r))
            assert first * second > 0
        # Four-row rectangle complementation preserves alternating parity.
        for size in range(4 * M + 1):
            assert (-1) ** size == (-1) ** (4 * M - size)


if __name__ == "__main__":
    check_degree_one_mismatch()
    check_target_parameter_chamber()
    check_column_signs_and_complement_parity()
    print("Note 1978 endpoint-defect Pfaff obstruction: PASS")
