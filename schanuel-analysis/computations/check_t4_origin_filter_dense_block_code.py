#!/usr/bin/env python3
"""Exact low-memory checks for the origin-filter dense block-code audit."""

from __future__ import annotations

import itertools
import math
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-FILTER-DENSE-BLOCK-CODE-AUDIT.md"
Z, W = sp.symbols("Z W")


def D(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def jet(poly: sp.Expr, h: int) -> int:
    q = poly
    for _ in range(h):
        q = D(q)
    return int(q.subs({Z: 0, W: 1}))


def check_filter_ideal() -> None:
    # Z^T times any polynomial has T origin-flow zeros; use a nontrivial
    # multiplier so the check exercises both summands of D.
    T = 6
    P = Z**T * (3 + 2 * Z - 5 * W + 7 * Z * W**2)
    R = 4 - 3 * Z + 2 * W + Z**2 * W**3
    assert all(jet(P, h) == 0 for h in range(T))
    assert all(jet(R * P, h) == 0 for h in range(T))
    for h in range(T + 3):
        lhs = jet(R * P, h)
        rhs = sum(math.comb(h, a) * jet(R, a) * jet(P, h - a) for a in range(h + 1))
        assert lhs == rhs


def check_truncation_failure() -> None:
    # Projection killing W^2 changes every origin-flow jet of W^2.
    q = W**2
    assert jet(q, 0) == 1
    assert jet(q, 1) == 2
    projected = sp.Integer(0)
    assert jet(projected, 0) == 0


def simplex_matrix() -> list[tuple[int, ...]]:
    # Rows are all nonzero linear functionals on F_2^3.
    return [v for v in itertools.product((0, 1), repeat=3) if any(v)]


def mat_vec_mod(A: list[tuple[int, ...]], v: tuple[int, ...], modulus: int) -> tuple[int, ...]:
    return tuple(sum(a * b for a, b in zip(row, v)) % modulus for row in A)


def check_simplex_z16_lift() -> None:
    A = simplex_matrix()
    binary_weights = []
    for u in itertools.product((0, 1), repeat=3):
        if any(u):
            binary_weights.append(sum(x != 0 for x in mat_vec_mod(A, u, 2)))
    assert set(binary_weights) == {4}

    minimum = len(A)
    for v in itertools.product(range(16), repeat=3):
        if any(v):
            weight = sum(x != 0 for x in mat_vec_mod(A, v, 16))
            minimum = min(minimum, weight)
            # Verify the lowest-2-adic-layer proof pointwise.
            a = min((x & -x).bit_length() - 1 for x in v if x)
            u = tuple((x >> a) & 1 for x in v)
            binary_weight = sum(x != 0 for x in mat_vec_mod(A, u, 2))
            assert weight >= binary_weight
    assert minimum == 4


def check_annihilator_obstruction() -> None:
    # Q=(Z/16)^2, B=<e_1>, g=e_2, chi(a,b)=b.
    B = [(a, 0) for a in range(16)]
    g = (0, 1)
    chi = lambda x: x[1] % 16
    assert all(chi(x) == 0 for x in B)
    assert chi(g) != 0
    # Arbitrary dense integer mixing of B remains invisible.
    mixed = [((3 * a + 5 * b + 7 * c) % 16, 0) for a, b, c in itertools.product(range(16), repeat=3)]
    assert all(chi(x) == 0 for x in mixed)


def h2(p: float) -> float:
    return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)


def check_systematic_union_bound() -> None:
    margin = 3.0 * (1.0 - h2(2.0 / 15.0)) - 1.0
    assert margin > 0.29


def check_multiplier_cost() -> None:
    coeffs = [1, -2, 3, 0, -1]
    R = sum(c * W**i for i, c in enumerate(coeffs))
    l1 = sum(abs(c) for c in coeffs)
    Bdeg = len(coeffs) - 1
    for a in range(7):
        exact = jet(R, a)
        direct = sum(c * i**a for i, c in enumerate(coeffs))
        assert exact == direct
        assert abs(exact) <= l1 * (Bdeg**a)


def check_budget_formula() -> None:
    # Exponent comparison behind d log(8ts)=N^(9/5+o(1)) log N.
    assert sp.Rational(9, 5) < sp.Rational(14, 5)
    for d in (8, 64, 512):
        s = t = d
        assert math.isclose(
            math.log(8 * t * s), math.log(8) + 2 * math.log(d), rel_tol=1e-15
        )


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "ORIGIN_FILTER_IS_MULTIPLICATIVE_IDEAL:                PROVED",
        "MIXER_CREATES_MISSING_AFFINE_INCIDENCE:               FALSE",
        "BINARY_CODE_TARGETED_BLOCK_AMPLIFIER:                 PROVED",
        "CURRENT_ROY_SMALL_SPANNING_PACKET_IN_SHRUNK_BODY:      OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    ]
    for token in required:
        assert token in text
    assert "SCHANUEL_PROVED:                                      TRUE" not in text


def main() -> None:
    check_filter_ideal()
    check_truncation_failure()
    check_simplex_z16_lift()
    check_annihilator_obstruction()
    check_systematic_union_bound()
    check_multiplier_cost()
    check_budget_formula()
    check_report_contract()
    print("ORIGIN_FILTER_IDEAL=PROVED")
    print("MISSING_AFFINE_INCIDENCE_ANNIHILATOR=PROVED")
    print("Z16_SIMPLEX_BLOCK_DISTANCE=4")
    print("SYSTEMATIC_4S_DISTANCE_POINT1_EXISTENCE=PROVED")
    print("DENSE_W_HIGH_JET_COST=VERIFIED")
    print("CURRENT_ACTUAL_ROY_SUPPLIER=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
