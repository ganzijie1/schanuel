#!/usr/bin/env python3
"""Numerical ledger checks for Note 1904's toric support-entropy error."""

from __future__ import annotations

import math


def log_simplex_lattice_count(degree: int, dimension: int) -> float:
    # log binomial(degree+dimension, dimension), evaluated without overflow.
    return (
        math.lgamma(degree + dimension + 1)
        - math.lgamma(degree + 1)
        - math.lgamma(dimension + 1)
    )


def check_quartic_support_entropy() -> None:
    dimension = 4
    previous_ratio = float("inf")
    for r in [8, 16, 32, 64, 128]:
        degree = r**4
        log_n = log_simplex_lattice_count(degree, dimension)
        # Lattice support entropy is logarithmic in the quartic degree.
        assert log_n <= dimension * math.log(degree + dimension) + 1e-9
        assert log_n / r < previous_ratio
        previous_ratio = log_n / r
    assert previous_ratio < 0.7


def check_homogeneous_mixed_weight() -> None:
    # For P_i=delta_i Delta, D=product(delta_i), D_i=D/delta_i.
    degrees = [7, 11, 13]
    total = math.prod(degrees)
    effective = []
    for delta in degrees:
        omitted = total // delta
        effective.append(total / omitted)
    assert effective == degrees

    supports = [math.comb(delta + 3, 3) for delta in degrees]
    normalized_entropy = sum(
        math.log(number) / delta for number, delta in zip(supports, degrees)
    )
    assert normalized_entropy < sum(3 * math.log(delta + 3) / delta for delta in degrees)


def check_polynomial_degree_errors_are_little_o() -> None:
    k_support = 4
    k_mixed = 9
    previous = float("inf")
    for r in [16, 32, 64, 128, 256]:
        safe_error = (k_support + k_mixed) * math.log(r) + 2.0
        ratio = safe_error / r
        assert ratio < previous
        previous = ratio
    assert previous < 0.4


def check_growing_packet_threshold() -> None:
    # c_r log r=o(r) is sufficient; sqrt(r) equations pass, r/log(r) do not.
    for r in [100, 400, 1600, 6400]:
        sublinear = math.sqrt(r) * math.log(r) / r
        borderline = (r / math.log(r)) * math.log(r) / r
        assert sublinear < 0.5
        assert abs(borderline - 1.0) < 1e-12


def main() -> None:
    check_quartic_support_entropy()
    check_homogeneous_mixed_weight()
    check_polynomial_degree_errors_are_little_o()
    check_growing_packet_threshold()
    print("Note 1904 toric packet error checks: PASS")


if __name__ == "__main__":
    main()

