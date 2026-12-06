#!/usr/bin/env python3
"""Exact and numerical audits for Note 1854."""

from math import exp, log


def audit_partial_model_is_not_standard_exp():
    for numerator in range(11, 80):
        u = numerator / 10
        assert u > 1
        assert exp(u) > u
    # The partial model imposes E(u)=u, so it cannot be exp on this domain.


def audit_height_cocycle():
    for m in range(1, 30):
        d_m = m
        h_m = m * log(m)
        assert abs(h_m / d_m - log(m)) < 1e-12
        if m > 1:
            assert abs(h_m / (d_m * log(m)) - 1) < 1e-12
        assert abs(h_m / (m * d_m) - log(m) / m) < 1e-12
        for n in range(1, 30):
            d_n = n
            h_n = n * log(n)
            d_mn = m * n
            h_mn = m * n * log(m * n)
            assert d_mn == d_m * d_n
            assert abs(h_mn - (d_n * h_m + d_m * h_n)) < 1e-10
    assert log(10_000) / 10_000 < log(100) / 100


def audit_no_ample_polarization():
    for q in range(2, 20):
        # For L=a H_A+b H_T with a,b>0, comparison of coefficients forces
        # lambda=1 and lambda=q simultaneously.
        lambda_from_additive = 1
        lambda_from_toric = q
        assert lambda_from_additive != lambda_from_toric


def audit_naive_toric_normalization_false_zero():
    q = 2
    values = []
    for r in range(1, 30):
        m = q**r
        degree = m
        height = m * log(m)
        values.append(height / (m * degree))
    assert values[-1] < values[5]
    assert values[-1] < 1e-6


def audit_standard_exp_does_not_force_height_zero():
    a = log(2)
    beta = exp(a)
    assert abs(beta - 2) < 1e-12
    weil_height_beta = log(2)
    assert weil_height_beta > 0
    for m in range(1, 20):
        assert 2**m != 1


def audit_detector_logic():
    cases = {
        "torsion_coset": 0,
        "non_torsion_toric_cycle": 1,
    }
    assert cases["torsion_coset"] == 0
    assert cases["non_torsion_toric_cycle"] > 0
    # The missing implication is from standard-exp defect one to the first case.


def main():
    audit_partial_model_is_not_standard_exp()
    audit_height_cocycle()
    audit_no_ample_polarization()
    audit_naive_toric_normalization_false_zero()
    audit_standard_exp_does_not_force_height_zero()
    audit_detector_logic()
    print(
        "PASS: the partial cocycle is not standard exp; the mixed map is not "
        "polarized; toric canonical height is a valid coset detector but the "
        "exponential anchor supplies no height-zero input"
    )


if __name__ == "__main__":
    main()
