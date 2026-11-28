#!/usr/bin/env python3
"""Exact exponent and endpoint checks for theta-smoothed equilibrium."""

from __future__ import annotations

from fractions import Fraction
from math import asin, floor, pi, sqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-THETA-SMOOTHED-ADELIC-EQUILIBRIUM-PROFILE.md"


def main() -> None:
    for B in (2, 3, 5, 16, 101, 1000):
        mass = 2 / pi * asin(1 / sqrt(B))
        assert 2 / (pi * sqrt(B)) <= mass <= 1 / sqrt(B)
        # The antiderivative after x=B sin^2(theta) gives exactly this mass.
        assert 0 < mass < 1

    t_power = Fraction(27, 20)
    b_power = Fraction(3, 5)
    endpoint_power = t_power - b_power / 2
    critical_theta = endpoint_power - 1
    assert endpoint_power == Fraction(21, 20)
    assert critical_theta == Fraction(1, 20)
    assert endpoint_power - Fraction(1, 20) == 1
    assert endpoint_power - Fraction(1, 20) - Fraction(1, 100) < 1

    # Largest-remainder rounding of arcsine Voronoi-cell masses gives exact
    # integer layer sizes and O(n/sqrt(B)+1) maximal loads.
    for B in (8, 17, 64, 125):
        boundaries = [0.0] + [j + 0.5 for j in range(B)] + [float(B)]
        cdf = lambda x: 2 / pi * asin(sqrt(x / B))
        masses = [cdf(boundaries[j + 1]) - cdf(boundaries[j]) for j in range(B + 1)]
        assert abs(sum(masses) - 1) < 1e-12
        assert max(masses) <= 2 / sqrt(B)
        for n in (B, 3 * B + 7, B * B):
            raw = [n * mass for mass in masses]
            loads = [floor(value) for value in raw]
            remainder = n - sum(loads)
            order = sorted(range(B + 1), key=lambda j: raw[j] - loads[j], reverse=True)
            for j in order[:remainder]:
                loads[j] += 1
            assert sum(loads) == n
            assert all(abs(loads[j] - raw[j]) < 1 for j in range(B + 1))
            assert max(loads) <= 2 * n / sqrt(B) + 1

    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "INTERVAL_LOG_EQUILIBRIUM_IS_ARCSINE:                PROVED",
        "ARCSINE_ENDPOINT_UNIT_CELL_MASS:                    THETA_B_MINUS_1_OVER_2",
        "SINGLE_LAYER_EQUILIBRIUM_ENDPOINT_POWER:            21/20",
        "THETA_SMOOTHING_CRITICAL_POWER:                     1/20",
        "THETA_SMOOTHING_STRICT_POWER_REQUIRED:              GREATER_THAN_1/20",
        "INTERLACED_INTEGRAL_EQUILIBRIUM_LAYERS:             OPEN",
        "INTEGER_ARCSINE_LOW_ORDER_LOAD_LAYERS:               PROVED",
        "LOW_ORDER_LAYERS_LIE_IN_ACTIVE_ORDER_T_KERNEL:       FALSE",
        "THETA_PREFIX_COMPOSITION_TO_ORDER_T:                 OPEN",
        "SAME_MAP_ADDITIVE_VALUATION_RETURN:                 OPEN",
        "THETA_SMOOTHED_ADELIC_EQUILIBRIUM:                 NOT_PROVED",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker

    print("T4_THETA_SMOOTHED_ADELIC_EQUILIBRIUM_PROFILE=PASS")
    print("SINGLE_LAYER_ENDPOINT_POWER=21/20")
    print("THETA_CRITICAL_SMOOTHING_POWER=1/20")
    print("SAME_MAP_RETURN=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
