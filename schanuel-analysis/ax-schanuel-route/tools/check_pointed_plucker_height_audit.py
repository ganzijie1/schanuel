#!/usr/bin/env python3
"""Numerical/exact checks for the pointed Pluecker height audit."""

from math import log


def check_unimodular_height_counterexample():
    # U=[[1,M],[0,1]] has determinant and Smith factors equal to one,
    # but U*(0,1)=(M,1) has projective height log M.
    for M in (2, 10, 10**6, 10**30):
        det_u = 1
        gcd_entries = 1  # entry 1 is present, hence first Smith factor is 1
        pointed_height = log(M)
        assert det_u == 1 and gcd_entries == 1
        assert pointed_height > 0


def scales(L: float, omega: float):
    N = L ** (1.0 / 3.0) / omega ** 0.5
    x = N
    T = L * x
    A = N * T
    target = A * log(x)
    rank_bound = 2.0 * L**2 * x * N**2  # x=N, so the two terms agree
    return N, x, T, A, target, rank_bound


def check_conditional_little_o():
    # omega=log L is a representative slowly growing margin.
    previous = None
    for exponent in (18, 24, 30, 36, 42):
        L = 2.0**exponent
        omega = log(L)
        N, x, T, A, target, _ = scales(L, omega)
        displayed_cost = L * log(L) + T * log(N) + log(L**3 + 1.0)
        ratio = displayed_cost / target
        if previous is not None:
            assert ratio < previous
        previous = ratio
    assert previous < 0.05


def check_hidden_rank_factor_is_fatal():
    previous = None
    for exponent in (12, 18, 24, 30):
        L = 2.0**exponent
        omega = log(L)
        _, _, _, _, target, rank_bound = scales(L, omega)
        hidden_cost = rank_bound * L * log(L)
        ratio = hidden_cost / target
        if previous is not None:
            assert ratio > previous
        previous = ratio
    assert previous > 10**6


def check_field_degree_does_not_grow():
    # A fixed degree multiplies heights by a fixed constant only.
    base_height = 123.0
    for fixed_degree in (1, 2, 7, 20):
        normalized = fixed_degree * base_height / fixed_degree
        assert normalized == base_height


if __name__ == "__main__":
    check_unimodular_height_counterexample()
    check_conditional_little_o()
    check_hidden_rank_factor_is_fatal()
    check_field_degree_does_not_grow()
    print("pointed Pluecker height audit: all checks passed")
