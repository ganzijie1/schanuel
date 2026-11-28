#!/usr/bin/env python3
"""Exact actual-T4 graded packet and same-evaluation rank obstruction."""

from __future__ import annotations

from math import gcd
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
REPORT = ROOT / "T4-ACTUAL-SIMULATED-MULTIPLICITY-PACKET-AUDIT.md"
MK = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))


def v3(value: int) -> int:
    assert value
    value = abs(value)
    out = 0
    while value % 3 == 0:
        value //= 3
        out += 1
    return out


def shifted_certificate(labels, source_size: int, degree: int) -> sp.SparseMatrix:
    entries = {}
    for coefficient, (mode, order) in zip(COEFFICIENTS, MK):
        if coefficient:
            index = labels.index((degree, mode, order))
            entries[(6 * index, 0)] = coefficient
    return sp.SparseMatrix(source_size, 1, entries)


def nonzero_smith(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[index, index]))
        for index in range(min(normal.shape))
        if normal[index, index]
    ]


def check_window(q: int) -> dict[str, object]:
    rows, labels, _phi, _a1, _d_k1, endpoint = build_endpoint(q)
    target_indices = [rows.index((degree, 0, 0)) for degree in range(q + 1)]
    target_packet = sp.SparseMatrix(
        endpoint.rows,
        q + 1,
        {(index, column): 1 for column, index in enumerate(target_indices)},
    )
    source_packet = sp.SparseMatrix.hstack(
        *(
            shifted_certificate(labels, endpoint.cols, degree)
            for degree in range(q + 1)
        )
    )

    # This is the actual labelled endpoint identity M z_s = 3 E_s.
    assert endpoint * source_packet == 3 * target_packet
    extracted = target_packet.T * endpoint * source_packet
    assert extracted == 3 * sp.eye(q + 1)

    prefix_records = []
    for rank in range(1, q + 2):
        prefix = extracted[:rank, :rank]
        determinant = int(prefix.det())
        factors = nonzero_smith(prefix)
        assert determinant == 3**rank
        assert v3(determinant) == rank
        assert factors == [3] * rank
        prefix_records.append((rank, determinant, v3(determinant)))

    # Only z_0 can contribute to the distinguished E_0 line, and it does so
    # by 3.  Thus the packet retains a=3 rather than multiplying certificates.
    first_row = sp.Matrix(extracted[0, :])
    assert list(first_row) == [3] + [0] * q
    assert gcd(*(abs(int(value)) for value in first_row if value)) == 3

    lam = evaluation_row(rows, 3, 0, 0)
    evaluated = lam * endpoint[: len(rows), :] * source_packet
    expected = sp.Matrix([[3 ** (degree + 1) for degree in range(q + 1)]])
    assert evaluated == expected
    assert nonzero_smith(evaluated) == [3]
    assert gcd(*(abs(int(value)) for value in evaluated)) == 3
    assert evaluated.rank() == 1
    if q >= 1:
        # The codomain has rank one, so its second and higher exterior
        # powers are the zero module.  The rank check is the matrix witness.
        assert evaluated.rows == 1 < 2
        assert evaluated.rank() < 2

    return {
        "q": q,
        "graded_rank": q + 1,
        "prefix_records": prefix_records,
        "packet_smith": [3] * (q + 1),
        "evaluated_smith": [3],
        "constant_certificate": 3,
    }


def main() -> None:
    records = [check_window(q) for q in range(7)]
    assert records[-1]["graded_rank"] == 7
    assert records[-1]["prefix_records"][-1] == (7, 3**7, 7)

    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "ACTUAL_GROWING_GRADED_PACKET: PROVED",
        "PREFIX_NONVANISHING_BEFORE_EVALUATION: PROVED",
        "DISTINGUISHED_CONSTANT_CERTIFICATE: a_q=3",
        "SAME_ACTUAL_EVALUATION_SMITH_CONTENT: 3",
        "CUMULATIVE_RETURN_TO_COMMON_INTEGER: IMPOSSIBLE_FOR_THIS_PACKET",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not used",
    ):
        assert anchor in text, anchor

    print("checked actual windows: q=0..6")
    print("all-q packet matrix: 3 I_(q+1)")
    print("prefix v_3(det): 1,...,q+1")
    print("same-evaluation Smith list: [3]")
    print("constant certificate retained: a_q=3")
    print("T4_ACTUAL_SIMULATED_MULTIPLICITY_PACKET_AUDIT: PASS")


if __name__ == "__main__":
    main()
