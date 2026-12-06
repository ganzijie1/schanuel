#!/usr/bin/env python3
"""Finite audit for Note 1829.

This checks the exponent ledger and a small exact Smith experiment.  It is
not an asymptotic theorem about the target relation.
"""

from __future__ import annotations

import math
from math import comb

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def egf_convolution(a: list[int], b: list[int], nmax: int) -> list[int]:
    return [
        sum(comb(n, k) * a[k] * b[n - k] for k in range(n + 1))
        for n in range(nmax)
    ]


def egf_power(a: list[int], exponent: int, nmax: int) -> list[int]:
    ans = [1] + [0] * (nmax - 1)
    for _ in range(exponent):
        ans = egf_convolution(ans, a, nmax)
    return ans


def maximal_minor_content(matrix: list[list[int]]) -> int:
    """Product of nonzero Smith entries for a full-row-rank matrix."""
    smith = smith_normal_form(Matrix(matrix), domain=ZZ)
    product = 1
    rank = 0
    for i in range(min(smith.rows, smith.cols)):
        entry = int(smith[i, i])
        if entry:
            product *= abs(entry)
            rank += 1
    assert rank == len(matrix)
    return product


def projection_index(d: int, truncation: int, width: int) -> int:
    """Index of {b : J_B b lies in J_H Z^M} in Z^(width+1)."""
    nmax = (d + 1) ** 2
    assert truncation <= nmax
    u = [0] + [2**n for n in range(1, nmax)]
    v = [0] + [math.factorial(n - 1) for n in range(1, nmax)]
    p = [1] + [-2**n for n in range(1, nmax)]
    upowers = [egf_power(u, i, nmax) for i in range(d + 1)]
    vpowers = [egf_power(v, j, nmax) for j in range(max(d, width) + 1)]
    hcolumns = [
        egf_convolution(p, egf_convolution(upowers[i], vpowers[j], nmax), nmax)
        for i in range(d + 1)
        for j in range(d + 1)
    ]
    hmatrix = [[column[n] for column in hcolumns] for n in range(truncation)]
    augmented = [
        [column[n] for column in hcolumns + vpowers[: width + 1]]
        for n in range(truncation)
    ]
    delta_h = maximal_minor_content(hmatrix)
    delta_augmented = maximal_minor_content(augmented)
    assert delta_h % delta_augmented == 0
    return delta_h // delta_augmented


def check_exponent_ledger() -> None:
    # If log(det Lambda)=d^delta and w=d^omega, Minkowski gives
    # h(B)=d^(max(delta-omega,0)); the measure costs the maximum of
    # delta+omega (when delta>omega) and 3*omega.
    def viable(alpha: float, delta: float, omega: float, lift: float) -> bool:
        coefficient_cost = delta + omega if delta > omega else 2 * omega
        return max(1.0, lift, coefficient_cost, 3 * omega) < alpha

    assert not viable(alpha=1.6, delta=1.6, omega=0.1, lift=1.0)
    assert not viable(alpha=1.6, delta=2.0, omega=0.1, lift=1.0)
    assert viable(alpha=1.6, delta=1.1, omega=0.1, lift=1.0)
    assert viable(alpha=1.8, delta=1.2, omega=0.3, lift=1.1)
    # The exact strict window for growing polynomial width.
    alpha, delta, omega = 1.7, 1.25, 0.2
    assert delta + omega < alpha and 3 * omega < alpha


def check_smith_samples() -> None:
    # Underdetermined d=3 samples: B=1 is already projection-saturated.
    for truncation in range(8, 16):
        assert projection_index(3, truncation, 0) == 1

    # At the square endpoint the fixed-B affine index is Note 1826's c_d.
    assert projection_index(2, 9, 0) == 423_911
    assert projection_index(3, 16, 0) == 195_160_300_966_438_410_006_737_928_984_812_683

    # Adding B columns does not annihilate the square-endpoint quotient.
    assert [projection_index(2, 9, w) for w in range(7)] == [
        423_911,
        4_239_110,
        4_239_110,
        33_912_880,
        271_303_040,
        1_085_212_160,
        1_085_212_160,
    ]
    assert projection_index(3, 16, 1) == 1_756_442_708_697_945_690_060_641_360_863_314_147

    # V^k has order k.  Once k >= T, the new jet column is zero, so the
    # quotient subgroup and hence its order stop changing.
    d2_saturation = projection_index(2, 9, 5)
    assert all(projection_index(2, 9, w) == d2_saturation for w in range(5, 11))
    d3_saturation = projection_index(3, 16, 9)
    assert all(projection_index(3, 16, w) == d3_saturation for w in range(9, 18))


if __name__ == "__main__":
    check_exponent_ledger()
    check_smith_samples()
    print("PASS: variable-width projection lattice ledger and Smith samples")
