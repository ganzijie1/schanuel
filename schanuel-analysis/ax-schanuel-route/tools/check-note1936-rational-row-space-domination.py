#!/usr/bin/env python3
"""Exact small scales and a uniform tail bound for Note 1936."""

from fractions import Fraction
from math import comb, e, factorial


def audit():
    # Exact arithmetic at the only scales not covered by the coarse tail.
    for n_scale in (1, 2):
        alpha, beta, degree = 66 * n_scale + 1, 7 * n_scale + 1, 6 * n_scale
        eta = Fraction(factorial(beta), factorial(alpha)) * sum(
            Fraction(comb(alpha + k, k), 1)
            * Fraction(alpha + 1, alpha + 1 - 2 * k) ** (beta + 1)
            for k in range(degree + 1)
        )
        # 225N is a rational upper bound for 1+R_{alpha,M}.
        epsilon_bound = (225 * n_scale) ** (2 * degree + 1) * eta
        connection = sum(comb(59 * n_scale, q) for q in range(degree + 1))
        combined = connection ** 2 * epsilon_bound
        assert combined < 1

    # For N >= 3, Note 1936 proves
    # K_N^2 epsilon_N <= C0 N^4 (C1/N^47)^N.
    c0 = (19 / 3) ** 3 * 225 * 2 * (11 / 9) ** 2
    c1 = (e * 59 / 6) ** 12 * 225**12 * 2**72 * (11 / 9) ** 7 / 7**59
    assert c0 * 3**4 * (c1 / 3**47) ** 3 < 1
    # This bounds F(N+1)/F(N) for every N >= 3.
    assert c1 * (4 / 3) ** 4 / 4**47 < 1


if __name__ == "__main__":
    audit()
    print("Note 1936 rational-row domination: PASS")
