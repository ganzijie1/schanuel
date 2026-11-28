#!/usr/bin/env python3
"""Exact low-memory audit of a controlled integer-shear selector alphabet."""

from __future__ import annotations

from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp

from check_t2_28_coordinate_pair_allb_selector_nogo import direction
from check_t2_b6_b8_central_defect_stabilization_samples import (
    actual_weighted_gram,
    joint_minor_gcd,
    sample_base,
)
from check_t2_fixed_b5_second_plucker_direction import primitive, wedge4


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-CONTROLLED-INTEGER-SHEAR-SELECTOR-AUDIT.md"
PAIRS = tuple(combinations(range(8), 2))

B14_EXPECTED_HISTOGRAM = {
    4: 1, 5: 8, 10: 7, 14: 1, 16: 7, 20: 134, 35: 3,
    40: 24, 60: 3, 70: 3, 80: 58, 112: 1, 140: 69,
    160: 6, 240: 2, 280: 5, 560: 32,
}


def canonical_plucker(u: sp.Matrix, v: sp.Matrix) -> tuple[int, ...]:
    coordinates = tuple(
        int(u[i] * v[j] - u[j] * v[i]) for i, j in PAIRS
    )
    content = 0
    for value in coordinates:
        content = gcd(content, abs(value))
    assert content > 0
    coordinates = tuple(value // content for value in coordinates)
    first = next(value for value in coordinates if value)
    if first < 0:
        coordinates = tuple(-value for value in coordinates)
    return coordinates


def controlled_alphabet() -> dict[tuple[int, ...], tuple[object, ...]]:
    """Coordinate planes and all one-step shears span(e_i +/- e_k, e_j)."""
    basis = [sp.eye(8)[:, i] for i in range(8)]
    alphabet: dict[tuple[int, ...], tuple[object, ...]] = {}
    for i, j in PAIRS:
        alphabet[canonical_plucker(basis[i], basis[j])] = ("coordinate", i, j)
    for i in range(8):
        for k in range(8):
            if i == k:
                continue
            for j in range(8):
                if j in (i, k):
                    continue
                for sign in (-1, 1):
                    key = canonical_plucker(basis[i] + sign * basis[k], basis[j])
                    alphabet.setdefault(key, ("shear", i, k, sign, j))
    assert len(alphabet) == 364
    assert sum(item[0] == "coordinate" for item in alphabet.values()) == 28
    return alphabet


def coordinate_images(base: dict[str, object]) -> tuple[sp.Matrix, ...]:
    right_inverse = base["right_inverse"]
    kernel = base["kernel"]
    defect = base["defect"]
    assert all(isinstance(item, sp.MatrixBase) for item in (
        right_inverse, kernel, defect
    ))
    return tuple(
        defect * wedge4(right_inverse.row_join(kernel[:, [i, j]]))
        for i, j in PAIRS
    )


def alphabet_gcds(
    base: dict[str, object],
    alphabet: dict[tuple[int, ...], tuple[object, ...]],
) -> list[tuple[tuple[object, ...], int]]:
    images = coordinate_images(base)
    p_prim = base["p_prim"]
    assert isinstance(p_prim, sp.MatrixBase)
    result = []
    for coefficients, label in alphabet.items():
        q_raw = sp.zeros(45, 1)
        for coefficient, image in zip(coefficients, images):
            if coefficient:
                q_raw += coefficient * image
        q_prim = primitive(q_raw)[0]
        value = joint_minor_gcd(sp.Matrix.hstack(p_prim, q_prim))
        result.append((label, value))
    return result


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "CONTROLLED_SHEAR_ALPHABET_SIZE: 364",
        "B14_CONTROLLED_SHEAR_PRIMITIVE_COUNT: 0",
        "CONTROLLED_SHEAR_ALLB_SELECTOR: REFUTED",
        "B12_UNIQUE_CONTROLLED_SHEAR: span(e1+e6,e5)",
        "B14_DENSE_HEIGHT1_SMITH: (1,1)",
        "B14_DENSE_HEIGHT1_SOURCE_DENOMINATOR: 1",
        "B14_FULL_KERNEL_OBSTRUCTION: FALSE",
        "HERMITE_BEZOUT_ALLB_TERMINATION: NOT_PROVED",
        "SYMBOLIC_ALLB_SELECTOR: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    alphabet = controlled_alphabet()

    b14 = sample_base(14)
    assert b14["steps"] == 1 and b14["kernel"].shape == (10, 8)
    values14 = alphabet_gcds(b14, alphabet)
    histogram14 = dict(sorted(Counter(value for _, value in values14).items()))
    assert histogram14 == B14_EXPECTED_HISTOGRAM
    assert all(value > 1 for _, value in values14)

    b12 = sample_base(12)
    assert b12["steps"] == 1
    values12 = alphabet_gcds(b12, alphabet)
    good12 = [label for label, value in values12 if value == 1]
    assert good12 == [("shear", 1, 6, 1, 5)]
    shear12 = direction(b12, sp.eye(8)[:, 1] + sp.eye(8)[:, 6], sp.eye(8)[:, 5])
    assert shear12["smith"] == (1, 1)
    assert shear12["source_denominator"] == 1
    gram12 = actual_weighted_gram(b12, shear12["target"])
    assert gram12[0, 0] > 0 and gram12.det() > 0

    u14 = sp.Matrix([-1, -1, 1, 1, 1, -1, 1, -1])
    v14 = sp.Matrix([-1, 1, 1, 0, 1, -1, -1, -1])
    assert max(map(abs, u14)) == max(map(abs, v14)) == 1
    assert max(map(abs, canonical_plucker(u14, v14))) == 2
    dense14 = direction(b14, u14, v14)
    assert dense14["smith"] == (1, 1)
    assert dense14["source_denominator"] == 1
    gram14 = actual_weighted_gram(b14, dense14["target"])
    assert gram14[0, 0] > 0 and gram14.det() > 0

    check_report_contract()
    print("controlled alphabet: 364 primitive coordinate/one-shear planes")
    print("B=14 controlled alphabet: 0/364 primitive; exact histogram verified")
    print("B=12 unique success: span(e1+e6,e5); Smith (1,1); source denominator 1")
    print("B=14 dense height-1 witness: Smith (1,1); source denominator 1")
    print("B=12 and B=14 actual weighted Grams: positive definite")
    print("symbolic all-B selector and Hermite/Bezout termination: not proved")
    print("T2_CONTROLLED_INTEGER_SHEAR_SELECTOR: PASS")


if __name__ == "__main__":
    main()
