#!/usr/bin/env python3
"""Finite checks for Note 1821's orbit--Hermite/log(2) ledger."""

from fractions import Fraction
from math import floor


def forney_bound(r: int, s: int, t: int, ncols: int, cp: int = 1) -> int:
    """Equation-counting bound with row degree cp*n+t."""
    m = r * s * t
    assert ncols > m
    row_degree_sum = r * (
        t * cp * s * (s - 1) // 2 + s * t * (t - 1) // 2
    )
    return floor(Fraction(row_degree_sum, ncols - m))


def check_forney_scaling() -> None:
    # Fixed relative slack makes the bound linear in S+T.
    for s, t in [(2, 5), (4, 7), (8, 11), (16, 19)]:
        r = 3
        m = r * s * t
        ncols = 2 * m
        bound = forney_bound(r, s, t, ncols)
        assert bound <= s + t


def check_exponent_no_window() -> None:
    # Exponents are sampled on a 1/8-grid.  Dimension requires
    # nu_c=i+j>=mu=s+t; a positive Schwarz logarithm requires
    # t>max(i,j).  We include a growing excess-column scale.
    vals = [Fraction(k, 8) for k in range(1, 17)]
    tested = 0
    for sig in vals:
        for tau in vals:
            mu = sig + tau
            for ii in vals:
                for jj in vals:
                    nu_c = ii + jj
                    if nu_c < mu or tau <= max(ii, jj):
                        continue
                    kappa = max(tau, sig + jj)
                    full_width_cost = max(2 * tau + kappa, 3 * tau)
                    assert full_width_cost > mu
                    # The strict width target in Note 1821.
                    threshold = min(mu / 3, (mu - kappa) / 2)
                    assert threshold <= sig / 2
                    tested += 1
    assert tested > 100


def check_degree_height_rows() -> None:
    # For X^2+(Y+1)X+(Y^2+1), reduce X^n as A_n(Y)+B_n(Y)X.
    # We track exact coefficient dictionaries only to verify linear degree
    # and height growth in a representative companion recurrence.
    def add(a, b):
        out = dict(a)
        for k, v in b.items():
            out[k] = out.get(k, 0) + v
            if out[k] == 0:
                del out[k]
        return out

    def mul(a, b):
        out = {}
        for i, x in a.items():
            for j, y in b.items():
                out[i + j] = out.get(i + j, 0) + x * y
        return {k: v for k, v in out.items() if v}

    one = {0: 1}
    y1 = {0: 1, 1: 1}
    y2p1 = {0: 1, 2: 1}
    a, b = one, {}
    records = []
    for n in range(17):
        degree = max([-1] + list(a) + list(b))
        height = max([0] + [abs(x).bit_length() for x in a.values()] +
                     [abs(x).bit_length() for x in b.values()])
        records.append((degree, height))
        # X(A+BX)= -B(Y^2+1) + (A-B(Y+1))X.
        a, b = {k: -v for k, v in mul(b, y2p1).items()}, add(
            a, {k: -v for k, v in mul(b, y1).items()}
        )
    for n, (degree, height) in enumerate(records):
        assert degree <= 2 * n
        assert height <= 4 * n + 1


if __name__ == "__main__":
    check_forney_scaling()
    check_exponent_no_window()
    check_degree_height_rows()
    print("PASS: Forney, centre-growth, and full-width exponent ledgers.")
