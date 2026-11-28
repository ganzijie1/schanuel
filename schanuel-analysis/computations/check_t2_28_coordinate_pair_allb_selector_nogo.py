#!/usr/bin/env python3
"""Low-memory exact audit of the 28-coordinate-pair all-B selector no-go."""

from __future__ import annotations

from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t2_b6_b8_central_defect_stabilization_samples import (
    actual_weighted_gram,
    denominator,
    sample_base,
)
from check_t2_fixed_b5_second_plucker_direction import primitive, wedge4


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-28-COORDINATE-PAIR-ALLB-SELECTOR-NOGO.md"
PAIRS = tuple(combinations(range(8), 2))

B10_EXPECTED_GCDS = {
    (0, 1): 15, (0, 2): 15, (0, 3): 15, (0, 4): 5,
    (0, 5): 15, (0, 6): 15, (0, 7): 18,
    (1, 2): 15, (1, 3): 15, (1, 4): 15, (1, 5): 5,
    (1, 6): 3, (1, 7): 15,
    (2, 3): 9, (2, 4): 3, (2, 5): 15, (2, 6): 15,
    (2, 7): 5,
    (3, 4): 3, (3, 5): 15, (3, 6): 5, (3, 7): 15,
    (4, 5): 15, (4, 6): 45, (4, 7): 15,
    (5, 6): 15, (5, 7): 15, (6, 7): 15,
}


def joint_minor_gcd(matrix: sp.MatrixBase) -> int:
    result = 0
    for row_a, row_b in combinations(range(matrix.rows), 2):
        minor = (
            matrix[row_a, 0] * matrix[row_b, 1]
            - matrix[row_b, 0] * matrix[row_a, 1]
        )
        result = gcd(result, abs(int(minor)))
    return result


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[index, index]))
        for index in range(min(normal.shape))
        if normal[index, index]
    )


def direction(base: dict[str, object], u: sp.Matrix, v: sp.Matrix) -> dict[str, object]:
    kernel = base["kernel"]
    right_inverse = base["right_inverse"]
    defect = base["defect"]
    p_prim = base["p_prim"]
    tau_prim = base["tau_prim"]
    assert all(isinstance(item, sp.MatrixBase) for item in (
        kernel, right_inverse, defect, p_prim, tau_prim
    ))
    assert kernel.shape == (10, 8) and u.shape == (8, 1) and v.shape == (8, 1)
    assert sp.Matrix.hstack(u, v).rank() == 2

    sigma_raw = wedge4(
        right_inverse.row_join(kernel * u).row_join(kernel * v)
    )
    q_raw = defect * sigma_raw
    q_prim, q_den, q_content = primitive(q_raw)
    target = sp.Matrix.hstack(p_prim, q_prim)
    sigma_q = sp.Rational(q_den, q_content) * sigma_raw
    sigma_tilde = sigma_q - tau_prim
    assert defect * sigma_tilde == q_prim - p_prim
    return {
        "target": target,
        "minor_gcd": joint_minor_gcd(target),
        "smith": smith_factors(target),
        "source_denominator": denominator(sigma_tilde),
    }


def coordinate_pair_spectrum(base: dict[str, object]) -> dict[tuple[int, int], int]:
    spectrum = {}
    for i, j in PAIRS:
        item = direction(base, sp.eye(8)[:, i], sp.eye(8)[:, j])
        spectrum[(i, j)] = int(item["minor_gcd"])
    return spectrum


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "B10_KERNEL_DIMENSION: 8",
        "B10_COORDINATE_PAIR_COUNT: 28",
        "B10_COORDINATE_PAIR_PRIMITIVE_COUNT: 0",
        "B10_COORDINATE_PAIR_GCD_SPECTRUM: {3,5,9,15,18,45}",
        "CURRENT_28_PAIR_ALLB_SELECTOR: REFUTED",
        "B10_FULL_KERNEL_PRIMITIVE_DIRECTION: CONSTRUCTED",
        "B10_GENERAL_DIRECTION_SMITH: (1,1)",
        "B24_COORDINATE_PAIR_1_5_SMITH: (1,1)",
        "PERMANENT_EVEN_NO_GO: FALSE",
        "INFINITE_FAILURE_FAMILY: NOT_PROVED",
        "QUASIPOLYNOMIAL_SMITH_PATTERN: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    b10 = sample_base(10)
    assert b10["kernel"].shape == (10, 8)
    assert b10["steps"] == 1
    spectrum = coordinate_pair_spectrum(b10)
    assert spectrum == B10_EXPECTED_GCDS
    assert len(spectrum) == 28 and all(value > 1 for value in spectrum.values())
    assert set(spectrum.values()) == {3, 5, 9, 15, 18, 45}

    # This decomposable plane is not one of the 28 coordinate two-planes.
    u10 = sp.Matrix([0, 0, 0, 1, -1, 0, 0, 0])
    v10 = sp.Matrix([0, 0, 1, 0, 0, 0, 0, 0])
    general10 = direction(b10, u10, v10)
    assert general10["minor_gcd"] == 1
    assert general10["smith"] == (1, 1)
    assert general10["source_denominator"] == 1
    gram10 = actual_weighted_gram(b10, general10["target"])
    assert gram10[0, 0] > 0 and gram10.det() > 0

    b24 = sample_base(24)
    assert b24["steps"] == 1
    coordinate24 = direction(b24, sp.eye(8)[:, 1], sp.eye(8)[:, 5])
    assert coordinate24["minor_gcd"] == 1
    assert coordinate24["smith"] == (1, 1)
    assert coordinate24["source_denominator"] == 22537
    gram24 = actual_weighted_gram(b24, coordinate24["target"])
    assert gram24[0, 0] > 0 and gram24.det() > 0

    check_report_contract()
    print("B=10 coordinate pairs: 0/28 primitive; gcd spectrum {3,5,9,15,18,45}")
    print("B=10 general plane: u=e3-e4, v=e2; Smith (1,1); source denominator 1")
    print("B=24 coordinate pair (1,5): Smith (1,1); source denominator 22537")
    print("both actual weighted Grams: positive definite")
    print("infinite failure family and quasipolynomial Smith pattern: not proved")
    print("T2_28_COORDINATE_PAIR_ALLB_SELECTOR_NOGO: PASS")


if __name__ == "__main__":
    main()
