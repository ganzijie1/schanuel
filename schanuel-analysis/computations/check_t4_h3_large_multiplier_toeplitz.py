#!/usr/bin/env python3
"""Exact checks for the large-multiplier block-Toeplitz audit.

The model packet is q_1=1-HV, q_2=V^d.  For multiplier cutoff E the
columns are V^e q_j, 0<=e<=E.  The distinguished row is the constant
coefficient.  All lattice invariants are computed exactly; floating point
is used only for display.
"""

from __future__ import annotations

import math

import sympy as sp

from check_t4_h3_unsplit_curve_krylov_mapping_cone import (
    V,
    W,
    Z,
    lattice_data,
    q_grid,
)


def toeplitz_packet(d: int, H: int, E: int, copies: int = 1) -> list[sp.Expr]:
    base = []
    for e in range(E + 1):
        base.extend((sp.expand(V**e * (1 - H * V)), V ** (e + d)))
    return base * copies


def explicit_bezout_norm_sq(d: int, H: int) -> int:
    # (sum_{i<d} H^i V^i)(1-HV) + H^d V^d = 1.
    return H ** (2 * d) + sum(H ** (2 * i) for i in range(d))


def evaluation_lower_sq(d: int, H: int, E: int, copies: int = 1) -> sp.Rational:
    # Cauchy at V=1/H: sum_l B_l(1/H)=H^d.
    eval_norm_sq = sum(sp.Rational(1, H ** (2 * i)) for i in range(E + 1))
    return sp.Rational(H ** (2 * d), copies) / eval_norm_sq


def same_polynomial(d: int, H: int) -> sp.Expr:
    R = 1 - H * Z - d * Z ** (d - 1)
    return sp.expand(3 * Z**d + (W - 3) * R)


def self_check() -> None:
    for d, H in ((2, 2), (3, 5), (4, 3)):
        previous = None
        for E in (d - 1, d, d + 2, d + 5):
            data = lattice_data(toeplitz_packet(d, H, E))
            assert data is not None
            assert data["index"] == 1
            assert evaluation_lower_sq(d, H, E) <= data["covol_sq"]
            assert data["covol_sq"] <= explicit_bezout_norm_sq(d, H)
            if previous is not None:
                # Enlarging the multiplier space cannot increase the shortest
                # orthogonal representative of the returning class.
                assert data["covol_sq"] <= previous
            previous = data["covol_sq"]

        # Duplicating every source block preserves the image and divides the
        # quotient metric by sqrt(copies), exactly.
        one = lattice_data(toeplitz_packet(d, H, d + 2, copies=1))
        assert one is not None
        for copies in (2, 3, 5):
            many = lattice_data(toeplitz_packet(d, H, d + 2, copies=copies))
            assert many is not None
            assert many["index"] == 1
            assert many["covol_sq"] * copies == one["covol_sq"]
            assert evaluation_lower_sq(d, H, d + 2, copies) <= many["covol_sq"]

        # The hard pair is realized by two consecutive corrected Roy jets of
        # one integral P at m=0, up to the harmless common factor 3.
        jets = q_grid(same_polynomial(d, H), M=0, K=2)
        assert sp.expand(jets[0] - 3 * V**d) == 0
        assert sp.expand(jets[1] - 3 * (1 - H * V)) == 0


def scan() -> None:
    print("d H E | index covol lower explicit-upper")
    for d, H in ((3, 5), (4, 3), (5, 2)):
        for E in (d - 1, d, d + 2, d + 5):
            data = lattice_data(toeplitz_packet(d, H, E))
            assert data is not None
            lower = math.sqrt(float(evaluation_lower_sq(d, H, E)))
            upper = math.sqrt(explicit_bezout_norm_sq(d, H))
            covol = math.sqrt(float(data["covol_sq"]))
            print(d, H, E, "|", data["index"], f"{covol:.9f}",
                  f"{lower:.9f}", f"{upper:.9f}")

    print("\nduplicate blocks: d=4, H=3, E=6")
    print("copies | covol sqrt(copies)*covol")
    for copies in (1, 2, 3, 5):
        data = lattice_data(toeplitz_packet(4, 3, 6, copies))
        assert data is not None
        covol = math.sqrt(float(data["covol_sq"]))
        print(copies, "|", f"{covol:.9f}", f"{math.sqrt(copies) * covol:.9f}")


if __name__ == "__main__":
    self_check()
    scan()
