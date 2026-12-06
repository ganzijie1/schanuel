#!/usr/bin/env python3
"""Exact checks for Note 1947's gap-pairing proof."""

from math import factorial

import sympy as sp


def check_scale(scale):
    length = 59 * scale
    endpoint = length - 1
    shift = 7 * scale
    a_parameter = length + shift + 1
    rho = [
        sp.Rational(
            factorial(a_parameter - k - 1),
            factorial(a_parameter - 1),
        )
        * sp.Rational(2 * length, 2 * length - k)
        for k in range(endpoint + 1)
    ]
    endpoint_weight = sp.Rational(
        factorial(a_parameter - 1), 2 * length
    )

    ratio_bound = sp.Rational(
        2 * length, (shift + 2) * (length + 1)
    )
    assert 4 * ratio_bound < 1

    for power in range(0, 10 * scale + 1):
        gap_terms = []
        for gap in range(1, endpoint + 1):
            mass = sum(
                rho[k]
                * rho[k + gap]
                * ((endpoint - k) * (endpoint - k - gap)) ** power
                for k in range(endpoint - gap + 1)
            )
            gap_terms.append(gap * gap * mass)

        positive_terms = [value for value in gap_terms if value > 0]
        assert all(
            positive_terms[j + 1] < positive_terms[j]
            for j in range(len(positive_terms) - 1)
        )

        alternating_gap_sum = sum(
            (-1) ** gap * gap_terms[gap]
            for gap in range(len(gap_terms))
        )

        moments = [
            endpoint_weight
            * sum(
                (-1) ** k
                * rho[k]
                * (endpoint - k) ** degree
                for k in range(endpoint + 1)
            )
            for degree in range(power, power + 3)
        ]
        turan = moments[1] ** 2 - moments[0] * moments[2]
        assert turan == endpoint_weight**2 * alternating_gap_sum
        assert turan > 0


def main():
    # Exact rational sums grow quickly; two complete target-scale scans
    # suffice to audit the algebra, while the proof in the note is uniform.
    for scale in (1, 2):
        check_scale(scale)
    print("Note 1947 second-Turan-layer checks: PASS")


if __name__ == "__main__":
    main()
