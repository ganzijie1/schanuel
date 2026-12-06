#!/usr/bin/env python3
"""Mechanical checks for the scale and projective ledger in Note 1684."""

from fractions import Fraction
from math import ceil, log, sqrt


def check_dimensions() -> None:
    for S in range(2, 9):
        for T in range(3, 80):
            N = S * T
            for delta in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)):
                # Use a general M-column packet; square-packet rounding is
                # arithmetically harmless and is not part of this count.
                M = ceil((1 + float(delta)) * N)
                s_max = (M - 1) // S
                L_max = s_max - T
                assert S * s_max <= M - 1
                assert L_max <= ceil(float(delta) * T)
                assert M - N >= int(float(delta) * N)


def check_height_scales() -> None:
    # Raw derivative height is exactly S*T*(T-1)/2 times log r.
    for S in (2, 3, 5, 8):
        for T in (4, 11, 37):
            r = ceil(sqrt(2 * S * T))
            raw = sum(t for _n in range(S) for t in range(T)) * log(r)
            formula = S * T * (T - 1) / 2 * log(r)
            assert abs(raw - formula) < 1e-10
            target = T * log(T + 2)
            # The raw bound is genuinely one power of T worse.
            assert raw / target > (S * (T - 1) * log(r)) / (2 * log(T + 2)) - 1e-12

    # q=O_S(sqrt(T)) makes q^2 log q additive on the T log T scale.
    for S in (2, 4, 7):
        for T in (10, 100, 1000):
            q = S * sqrt(T)
            assert q * q * log(q + 2) <= (S * S) * T * log((S + 2) * (T + 2))


def check_projective_content_cancellation() -> None:
    # A common content h cancels from every evaluated projective ratio.
    theta = Fraction(7, 5)
    p = theta + 2
    q = 3 * theta - 1
    for M in (1, 7, 101, 10007):
        h = M * theta - 1
        assert h != 0
        c1, c2 = h * p, h * q
        assert c1 / c2 == p / q

    # A diagonal column normalization is paid coordinatewise/projectively,
    # not as the product of every factor.
    f = [Fraction(2), Fraction(3), Fraction(5), Fraction(7)]
    v = [Fraction(11), Fraction(13), Fraction(17), Fraction(19)]
    transformed = [v[i] / f[i] for i in range(len(v))]
    for i in range(len(v)):
        for j in range(len(v)):
            assert transformed[i] / transformed[j] == (v[i] / v[j]) * (f[j] / f[i])


def check_s_uniformity() -> None:
    # A fixed-S theorem with C_S=S^2 never beats the schematic S/2 gain.
    for S in range(2, 100):
        C_S = S * S
        assert C_S >= S / 2
    # An S-independent C0 eventually does.
    C0 = 12
    assert all(C0 < S / 2 for S in range(2 * C0 + 1, 100))

    # Conditional delta ordering: first make the Ferrers cost small, then
    # take S large enough to absorb the 1/delta Siegel constant.
    Cprime = 3
    C_siegel = 5
    delta = Fraction(1, 20)
    assert float(Cprime * delta) < Fraction(1, 4)
    S = 1000
    assert S > 4 * C_siegel / float(delta)


def main() -> None:
    check_dimensions()
    check_height_scales()
    check_projective_content_cancellation()
    check_s_uniformity()
    print("full contradiction ledger: all checks passed")


if __name__ == "__main__":
    main()
