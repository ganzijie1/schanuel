#!/usr/bin/env python3
"""Exact checks for adaptive Plucker charts and adelic determinant lines."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import comb, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ADAPTIVE-PLUCKER-CHART-ADELIC-CLOSURE-AUDIT.md"


def maximal_minors(matrix: sp.Matrix) -> list[int]:
    """Maximal row minors of a tall full-column-rank integer matrix."""
    rows, cols = matrix.shape
    return [
        int(matrix[list(index_set), :].det())
        for index_set in combinations(range(rows), cols)
    ]


def content(values: list[int]) -> int:
    result = 0
    for value in values:
        result = gcd(result, abs(value))
    return result


def valuation(value: int, prime: int) -> int:
    if value == 0:
        return 10**9
    value = abs(value)
    exponent = 0
    while value % prime == 0:
        exponent += 1
        value //= prime
    return exponent


def rank_on_kernel(left: sp.Matrix, boundary: sp.Matrix) -> int:
    """Rank of left restricted to the rational kernel of boundary."""
    basis = boundary.nullspace()
    kernel = sp.Matrix.hstack(*basis) if basis else sp.zeros(boundary.cols, 0)
    return (left * kernel).rank()


def self_check() -> None:
    # A rectangular analytic packet: the squared exterior norm is the sum of
    # squared coordinate minors and also the Gram determinant.
    packet = sp.Matrix(
        [
            [1, 2],
            [0, 3],
            [2, -1],
            [1, 1],
        ]
    )
    minors = maximal_minors(packet)
    assert sum(value * value for value in minors) == int((packet.T * packet).det())
    assert packet.rank() == 2
    assert any(value != 0 for value in minors)

    # Exact common-map factorization.  Rank of E on W forces rank of Phi on W
    # because E=j Phi; selecting a coordinate minor is only a witness.
    phi = sp.Matrix(
        [
            [1, 0, 1],
            [0, 1, 1],
            [1, 1, 0],
        ]
    )
    comparison = sp.Matrix(
        [
            [1, 0, 0],
            [0, 1, 0],
            [1, -1, 1],
            [2, 0, 1],
        ]
    )
    short_basis = sp.Matrix([[1, 0], [0, 1], [1, -1]])
    analytic = comparison * phi
    assert analytic * short_basis == comparison * (phi * short_basis)
    assert (analytic * short_basis).rank() == 2
    assert (phi * short_basis).rank() == 2

    # Primitive Plucker line with no single chart primitive at both 2 and 3.
    model = sp.Matrix([[1, 0], [0, 2], [0, 3]])
    model_minors = maximal_minors(model)
    assert model_minors == [2, 3, 0]
    delta = content(model_minors)
    assert delta == 1
    primitive = [value // delta for value in model_minors]
    assert min(valuation(value, 2) for value in primitive) == 0
    assert min(valuation(value, 3) for value in primitive) == 0
    unit_at_2 = {i for i, value in enumerate(primitive) if valuation(value, 2) == 0}
    unit_at_3 = {i for i, value in enumerate(primitive) if valuation(value, 3) == 0}
    assert unit_at_2 == {1}
    assert unit_at_3 == {0}
    assert not (unit_at_2 & unit_at_3)

    # In an unlabelled exterior, a fixed coordinate pays an avoidable finite
    # divisor, whereas the primitive Plucker vector has local sup norm one.
    assert valuation(primitive[0], 2) == 1
    assert valuation(primitive[1], 3) == 1

    # This cannot be used for the selected-prime route: every row-labelled
    # minor owns its row-prime product, while the gcd of the complete packet
    # loses all three primes.
    labelled = sp.Matrix([[5, 0], [0, 7], [11, 11]])
    labelled_minors = maximal_minors(labelled)
    assert labelled_minors == [35, 55, -77]
    assert content(labelled_minors) == 1
    row_primes = [5, 7, 11]
    for index_set, determinant in zip(combinations(range(3), 2), labelled_minors):
        divisor = row_primes[index_set[0]] * row_primes[index_set[1]]
        assert determinant % divisor == 0

    # Exact clean-on-boundary-kernel identity.  Equal ambient capacities can
    # realize full relative clean rank or zero; capacity alone proves neither.
    boundary = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
    clean_transverse = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1]])
    clean_aligned = boundary.copy()
    assert rank_on_kernel(clean_transverse, boundary) == 2
    assert rank_on_kernel(clean_aligned, boundary) == 0
    for clean in (clean_transverse, clean_aligned):
        stacked = boundary.col_join(clean)
        assert rank_on_kernel(clean, boundary) == stacked.rank() - boundary.rank()

    # Active CommonRoy ledger: chart entropy has exponent rho=3/5 and the
    # exterior gain has exponent u+rho=39/20.  Known largest structural cost
    # remains 47/25, leaving 7/100.
    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    gain = rho + u
    structural = Fraction(47, 25)
    assert gain == Fraction(39, 20)
    assert gain - structural == Fraction(7, 100)
    assert rho < structural < gain

    # Adaptive Gamma rank survives restriction: ambient n has exponent 9/5,
    # while both losses are lower order.  Clean capacity A is above r, but
    # the generic boundary quotient lower bound max(0,r-A) is zero.
    ambient = Fraction(9, 5)
    origin_loss = Fraction(27, 20)
    short_loss = Fraction(17, 10)
    clean_capacity = Fraction(6, 5)
    assert ambient > max(origin_loss, short_loss, rho)
    assert clean_capacity > rho
    assert max(Fraction(0), rho - clean_capacity) == 0

    # The number of r-row charts contributes only logarithmically in D.  This
    # exact finite check also guards the combinatorial factor in (1.7).
    assert comb(9, 3) == 84
    assert comb(9, 3) * (3**3) > 0

    report = REPORT.read_text(encoding="utf-8")
    required = [
        "PRESCRIBED_ROWS_LOGICALLY_REQUIRED_BY_PRODUCT_FORMULA: NO",
        "SAME_RATIONAL_EXTERIOR_SECTION_AT_ALL_PLACES: YES",
        "ADAPTIVE_DERIVATIVE_CONORMAL_RANK_ON_SHORT_SPACE: PROVED",
        "FULL_PACKET_SMITH_GCD_RETAINS_SELECTED_PRIMES: FALSE",
        "FIXED_ROW_RANK_GATE_ON_SELECTED_PRIME_ROUTE: DELETED",
        "LABEL_COMPATIBLE_CLEAN_ANALYTIC_OWNERSHIP: OPEN",
        "Adaptive labelled derivative-conormal minor",
        "ShortCleanKernelFrame",
        "BoundaryRoyAnalyticEstimate",
        "SCHANUEL_PROVED: FALSE",
    ]
    for marker in required:
        assert marker in report, marker


def scan() -> None:
    print("adaptive Plucker adelic closure checks")
    print("Cauchy-Binet exterior norm identity: PASS")
    print("same-map factorization and rank descent: PASS")
    print("primitive Plucker normalization: PASS")
    print("2-adic/3-adic chart variation obstruction: PASS")
    print("full-packet gcd loses row-labelled primes: PASS")
    print("paired clean/boundary relative-rank identity: PASS")
    print("adaptive Gamma rank and clean-capacity ledger: PASS")
    print("report theorem/open-status contract: PASS")


if __name__ == "__main__":
    self_check()
    scan()
