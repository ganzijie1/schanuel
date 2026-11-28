#!/usr/bin/env python3
"""Exact multinode Vandermonde audit on the literal actual T4 packet."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_actual_endpoint_finite_ski_audit import (
    COEFFICIENTS,
    build_endpoint,
)
from t4_actual_evaluation_row_intertwining import evaluation_row


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ACTUAL-MULTINODE-VANDERMONDE-RETURN-AUDIT.md"
MK = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))


def valuation(value: int, prime: int) -> int:
    assert value
    value = abs(value)
    out = 0
    while value % prime == 0:
        value //= prime
        out += 1
    return out


def shifted_certificate(labels, source_size: int, degree: int) -> sp.SparseMatrix:
    entries = {}
    for coefficient, (mode, order) in zip(COEFFICIENTS, MK):
        if coefficient:
            entries[(6 * labels.index((degree, mode, order)), 0)] = coefficient
    return sp.SparseMatrix(source_size, 1, entries)


def nonzero_smith(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[index, index]))
        for index in range(min(normal.shape))
        if normal[index, index]
    ]


def vandermonde(nodes: list[int], rank: int) -> sp.Matrix:
    return sp.Matrix([[node**degree for degree in range(rank)] for node in nodes])


def geometric_v3_formula(rank: int) -> int:
    return (
        rank
        + comb(rank, 2)
        + sum(
            (rank - difference) * valuation(2**difference - 1, 3)
            for difference in range(1, rank)
        )
    )


def check_actual_rank(rank: int) -> dict[str, object]:
    q = rank - 1
    rows, labels, _phi, _a1, _d_k1, endpoint = build_endpoint(q)
    source_packet = sp.SparseMatrix.hstack(
        *(
            shifted_certificate(labels, endpoint.cols, degree)
            for degree in range(rank)
        )
    )
    nodes = [3 * 2**index for index in range(rank)]
    evaluations = sp.Matrix.vstack(
        *(evaluation_row(rows, node, 0, 0) for node in nodes)
    )
    actual = evaluations * endpoint[: len(rows), :] * source_packet
    vander = vandermonde(nodes, rank)
    assert actual == 3 * vander

    determinant = int(actual.det())
    expected_det = 3**rank
    for left in range(rank):
        for right in range(left + 1, rank):
            expected_det *= nodes[right] - nodes[left]
    assert determinant == expected_det
    assert valuation(determinant, 3) == geometric_v3_formula(rank)

    # Prefixes use the first k nodes and first k degree directions.
    prefix_v3 = []
    for size in range(1, rank + 1):
        prefix = actual[:size, :size]
        assert prefix.det() != 0
        prefix_v3.append(valuation(int(prefix.det()), 3))

    # Returning coefficient coordinates integrally introduces det(V).
    det_v = int(vander.det())
    assert vander.adjugate() * actual == 3 * det_v * sp.eye(rank)

    return {
        "rank": rank,
        "nodes": nodes,
        "determinant_v3": valuation(determinant, 3),
        "prefix_v3": prefix_v3,
        "smith": nonzero_smith(actual),
        "return_denominator": abs(det_v),
    }


def check_consecutive_smith(rank: int) -> None:
    nodes = list(range(rank))
    matrix = 3 * vandermonde(nodes, rank)
    assert nonzero_smith(matrix) == [3 * factorial(index) for index in range(rank)]
    expected = 3**rank
    for index in range(1, rank):
        expected *= factorial(index)
    assert abs(int(matrix.det())) == expected


def main() -> None:
    records = [check_actual_rank(rank) for rank in range(1, 8)]
    for rank in range(1, 9):
        check_consecutive_smith(rank)

    assert [record["determinant_v3"] for record in records] == [
        1, 3, 7, 12, 19, 27, 38
    ]
    assert records[-1]["smith"] == [
        3,
        9,
        162,
        13608,
        4898880,
        7289533440,
        44087098245120,
    ]

    t0 = Fraction(6, 5)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    assert 3 * s1 == Fraction(99, 50) > u
    assert t0 + s1 == Fraction(93, 50) > u
    assert min(u / 3, u - t0) == Fraction(3, 20)

    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "FINITE_MULTINODE_MATRIX_3V: PROVED",
        "GROWING_NODES_IN_SAME_COMMONROY_BOX: OPEN",
        "VANDERMONDE_TOP_EXTERIOR_RETURN_INDEX: EXACT",
        "RETURN_TO_ORIGINAL_A_Q_EQUALS_3: IMPOSSIBLE AT RANK R_GE_2",
        "NEW_RESULTANT_CERTIFICATE_CONSUMER: OPEN",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not used",
    ):
        assert anchor in text, anchor

    print("actual geometric-node ranks checked: 1..7")
    print("v_3 determinants:", [record["determinant_v3"] for record in records])
    print("consecutive-node Smith theorem checked: ranks 1..8")
    print("adj(V)*(3V)=3*det(V)*I: exact")
    print("full geometric-node exponent costs: 99/50 and 93/50 > 27/20")
    print("thin-family raw acceptance threshold: rho < 3/20")
    print("T4_ACTUAL_MULTINODE_VANDERMONDE_RETURN_AUDIT: PASS")


if __name__ == "__main__":
    main()
