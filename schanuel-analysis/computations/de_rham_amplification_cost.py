"""Exact CDT cost for the 46-function de Rham amplification.

The script uses a rational test point xi=15/14 in the minimizing plateau of
the CDT integration-cost function.  No floating-point optimization enters the
reported arithmetic threshold.
"""

from __future__ import annotations

import math
from fractions import Fraction


def integration_cost(
    lower: Fraction, upper: Fraction, weight: Fraction
) -> Fraction:
    """Evaluate I_lower^upper(weight) exactly from the CDT definition."""
    scale = max(Fraction(1), weight)
    start = max(lower, Fraction(1))
    result = Fraction(0)

    left = min(lower, Fraction(1))
    if left < 1:
        cut = max(left, weight)
        if cut < 1:
            result += (1 - cut * cut) / 2 - weight * (1 - cut)

    breakpoints = {start, upper}
    for index in range(int(upper) + 3):
        candidates = (
            1 + index * scale,
            (index + 1) * scale - max(Fraction(0), weight - 1),
            index * scale,
        )
        breakpoints.update(
            point for point in candidates if start < point < upper
        )

    harmonic = [Fraction(0)]
    for index in range(1, int(upper) + 4):
        harmonic.append(harmonic[-1] + Fraction(1, index))

    ordered = sorted(breakpoints)
    for left, right in zip(ordered, ordered[1:]):
        midpoint = (left + right) / 2
        harmonic_index = int((midpoint - 1) // scale)
        denominator = int(
            (midpoint + max(Fraction(0), weight - 1)) // scale
        )
        result += harmonic[max(0, harmonic_index)] * (right - left)
        if denominator > 0:
            cut = max(left, denominator * weight)
            if cut < right:
                result += (
                    (right * right - cut * cut) / (2 * denominator)
                    - weight * (right - cut)
                )
    return result


def main() -> None:
    punctures = 12
    ranks = (1, 3, 4)
    h1_dimensions = tuple(1 + rank * (punctures - 2) for rank in ranks)
    assert h1_dimensions == (11, 31, 41)

    size = 46
    principal = Fraction(1, 5) * (1 - Fraction(12**2, size**2))
    principal += Fraction(1, 10) * (1 - Fraction(34**2, size**2))
    assert principal == Fraction(613, 2645)

    xi = Fraction(15, 14)
    integrated = Fraction(2, size**2) * (
        42 * xi + integration_cost(xi, Fraction(size), xi)
    )
    total = principal + integrated
    expected = Fraction(193484988176389613, 463068293195779200)
    assert total == expected

    rank_threshold = Fraction(size, size - 1) * total
    print("H1 dimensions:", h1_dimensions)
    print("tau_flat:", principal, float(principal))
    print("tau_sharp:", integrated, float(integrated))
    print("tau_46:", total, float(total))
    print("log rank threshold:", rank_threshold, float(rank_threshold))
    print("radius rank threshold:", math.exp(float(rank_threshold)))


if __name__ == "__main__":
    main()
