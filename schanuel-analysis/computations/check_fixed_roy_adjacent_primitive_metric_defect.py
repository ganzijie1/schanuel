"""Low-memory exact audit of primitive metric defect in an adjacent packet."""

from __future__ import annotations

import itertools
import math
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "FIXED-ROY-ADJACENT-PRIMITIVE-METRIC-DEFECT-AUDIT.md"


def maximal_minors(matrix: sp.Matrix) -> list[int]:
    rank = matrix.rank()
    assert rank == matrix.rows
    return [
        int(matrix[:, columns].det())
        for columns in itertools.combinations(range(matrix.cols), rank)
    ]


def invariants(matrix: sp.Matrix) -> tuple[int, int, list[int]]:
    minors = maximal_minors(matrix)
    content = math.gcd(*minors)
    norm_squared = sum(value * value for value in minors)
    return abs(content), norm_squared, minors


def literal_packet() -> tuple[sp.Matrix, sp.Matrix]:
    augmented = sp.Matrix([
        [7, 0, 5, 0, 13, 0, 8, 0],
        [0, 0, 0, 0, -4, 0, 12, 0],
        [0, 0, 0, 0, 9, 0, 6, 0],
    ])
    return augmented, augmented[1:, :]


def ski_change() -> sp.Matrix:
    returned = sp.Matrix([-2, 0, 3, 0, 0, 0, 0, 0])
    v = sp.Matrix([-1, 0, 1, 0, 0, 0, 0, 0])
    complement = [v + 2 * returned]
    augmented, _ = literal_packet()
    for index in (1, 3, 4, 5, 6, 7):
        basis_vector = sp.eye(8)[:, index]
        complement.append(basis_vector - int(augmented[0, index]) * returned)
    return sp.Matrix.hstack(returned, *complement)


def check_literal_packet() -> None:
    augmented, boundary = literal_packet()
    b_content, b_norm_squared, b_minors = invariants(boundary)
    m_content, m_norm_squared, m_minors = invariants(augmented)

    assert [value for value in b_minors if value] == [-132]
    assert [value for value in m_minors if value] == [-924, -660]
    assert b_content == m_content == 132
    assert b_norm_squared == 132**2
    assert m_norm_squared == 132**2 * 74
    assert b_norm_squared // b_content**2 == 1
    assert m_norm_squared // m_content**2 == 74

    change = ski_change()
    assert int(change.det()) == -1
    transformed_m = augmented * change
    transformed_b = boundary * change
    expected_m = sp.Matrix([
        [1, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, -4, 0, 12, 0],
        [0, 0, 0, 0, 9, 0, 6, 0],
    ])
    assert transformed_m == expected_m
    assert transformed_b == expected_m[1:, :]

    tb_content, tb_norm_squared, _ = invariants(transformed_b)
    tm_content, tm_norm_squared, _ = invariants(transformed_m)
    assert tb_content == tm_content == 132
    assert tb_norm_squared == tm_norm_squared == 132**2


def coordinate_defect_family(parameter: int) -> None:
    boundary = sp.zeros(2, 8)
    boundary[0, 6] = 1
    boundary[1, 7] = 1
    constant = sp.Matrix([[1, parameter, 0, 0, 0, 0, 0, 0]])
    augmented = constant.col_join(boundary)

    b_content, b_norm_squared, _ = invariants(boundary)
    m_content, m_norm_squared, nonzero_candidates = invariants(augmented)
    assert b_content == m_content == 1
    assert b_norm_squared == 1
    assert m_norm_squared == 1 + parameter**2
    expected_nonzero = [1, parameter] if parameter else [1]
    assert sorted(value for value in nonzero_candidates if value) == sorted(expected_nonzero)

    change = sp.eye(8)
    change[0, 1] = -parameter
    assert int(change.det()) == 1
    split_m = augmented * change
    split_b = boundary * change
    assert split_m[0, :] == sp.Matrix([[1, 0, 0, 0, 0, 0, 0, 0]])
    assert split_m[1:, :] == split_b
    assert invariants(split_b)[:2] == (1, 1)
    assert invariants(split_m)[:2] == (1, 1)


def check_report_scope() -> None:
    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "FIRST PACKET RAW PRIMITIVE EUCLIDEAN QUOTIENT        sqrt(74)",
        "FIRST PACKET SAME-OBJECT SKI EXTERIOR QUOTIENT       1 EXACTLY",
        "ARBITRARILY LARGE COORDINATE DEFECT AT a=1           PROVED",
        "PRODUCTION FIXED-METRIC POSITIVE DEFECT               OPEN",
        "FINITE-CUTOFF FREA                                   OPEN",
        "SCHANUEL                                             NOT CLAIMED",
    ]
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_literal_packet()
    for parameter in (-100, -7, -1, 0, 1, 2, 19, 1000):
        coordinate_defect_family(parameter)
    check_report_scope()
    print("PASS: fixed-Roy adjacent primitive metric defect audit")


if __name__ == "__main__":
    main()
