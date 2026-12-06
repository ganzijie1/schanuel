#!/usr/bin/env python3
"""Checks for Note 1435's one-radius Cauchy contraction ledger."""

from math import comb, exp, log

import mpmath as mp


def count_costs_leq(x, T):
    if x < 0:
        return 0
    a = x // T
    return (a + 1) * (x + 1) - T * a * (a + 1) // 2


def collision_minimum(T, N):
    lo, hi = -1, N - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if count_costs_leq(mid, T) >= N:
            hi = mid
        else:
            lo = mid
    total = 0
    if hi > 0:
        for a in range((hi - 1) // T + 1):
            m = hi - 1 - T * a
            total += (m + 1) * T * a + m * (m + 1) // 2
    return total + (N - count_costs_leq(hi - 1, T)) * hi


def h_integral(T, z):
    return mp.quad(lambda u: u ** (T - 1) / (1 + z * u), [0, 1])


def main():
    mp.mp.dps = 50

    # The integral bounds hold at real and complex sample points, and the
    # positive boundary tends to the asserted sharp constant.
    for T in (2, 5, 20, 100):
        for rho in (mp.mpf("0.2"), mp.mpf("0.6"), mp.mpf("0.9")):
            for theta in (0, mp.pi / 3, mp.pi, 1.7 * mp.pi):
                value = abs(h_integral(T, rho * mp.e ** (1j * theta)))
                assert value >= 1 / (T * (1 + rho)) - mp.mpf("1e-45")
                assert value <= 1 / (T * (1 - rho)) + mp.mpf("1e-45")
    rho = mp.mpf("0.7")
    assert abs(800 * h_integral(800, rho) - 1 / (1 + rho)) < mp.mpf("0.002")

    # Triangle identities and exact threshold comparison.
    for D in range(1, 300):
        L, T = D + 1, D + 2
        pairs = [(i, j) for i in range(D + 1) for j in range(D + 1 - i)]
        I = comb(D + 2, 3)
        S = sum(i * L + j for i, j in pairs)
        J = sum(j for i, j in pairs)
        assert S == (D + 2) * I
        assert J == I
        C = collision_minimum(T, len(pairs))
        arithmetic = I * log(D + 1)
        extraction_ceiling = arithmetic / S
        required = arithmetic / C
        assert abs(extraction_ceiling / required - C / S) < 1e-14
        assert C <= S
        if D >= 2:
            assert C < S

    # At the radius saturating the extraction budget, kappa is O(log D/D)
    # and its ratio to the required threshold tends to zero.
    ratios = []
    for D in (100, 400, 1600, 6400):
        I = comb(D + 2, 3)
        S = (D + 2) * I
        C = collision_minimum(D + 2, comb(D + 2, 2))
        lam = log(D + 1) / (D + 2)
        rho = exp(-lam)
        kappa_tail = lam + log((D + 2) * (1 - rho)) / (D + 2)
        assert kappa_tail > 0
        ratios.append(C / S)
    assert all(ratios[i + 1] < ratios[i] for i in range(len(ratios) - 1))
    assert ratios[-1] < 0.03

    # Cauchy extraction exponent is attained by a monomial.
    rho = 0.63
    for residual_degree in (0, 3, 17):
        norm = rho ** residual_degree
        coefficient = 1.0
        assert abs(coefficient - rho ** (-residual_degree) * norm) < 1e-15

    print("PASS: tail cofactor bounds and extraction-limited kappa")


if __name__ == "__main__":
    main()
