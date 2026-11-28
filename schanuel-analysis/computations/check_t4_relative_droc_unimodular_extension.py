#!/usr/bin/env python3
"""Exact relative-DROC block criterion and actual finite-window scan."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_t4_actual_endpoint_finite_ski_audit import (  # noqa: E402
    COEFFICIENTS,
    build_endpoint,
)


def semantic_row(q: int, rows, labels, a1, values: sp.Matrix) -> tuple:
    """Decode a source row independently of moving numeric offsets."""
    first_width = 9 * a1.cols
    decoded = []
    for index, value in enumerate(values):
        if value == 0:
            continue
        if index < first_width:
            k0 = index // a1.cols
            relation_column = index % a1.cols
            label_index, role = divmod(relation_column, 6)
            decoded.append(
                ("R", k0, labels[label_index], role, int(value))
            )
        else:
            local = index - first_width
            k1, row_index = divmod(local, len(rows))
            decoded.append(("F", k1, rows[row_index], int(value)))
    return tuple(decoded)


def main() -> None:
    # Sharp negative model: the relative shear needs a denominator three.
    m_bad = sp.diag(3, 1)
    owner_bad = sp.Matrix([1, 0])
    z_bad = sp.Matrix([1, 0])
    q_bad = sp.Matrix([[0, 1]])
    assert m_bad * z_bad == 3 * owner_bad
    assert q_bad * owner_bad == sp.zeros(1, 1)
    assert q_bad * m_bad == sp.Matrix([[0, 1]])
    assert any(int(value) % 3 for value in q_bad * m_bad)

    semantic_rows = {}
    ledgers = {}
    for window in range(5):
        rows, labels, _, a1, _, endpoint = build_endpoint(window)
        constant_index = rows.index((0, 0, 0))
        owner = sp.SparseMatrix(
            endpoint.rows, 1, {(constant_index, 0): 1}
        )
        z = sp.SparseMatrix(
            endpoint.cols,
            1,
            {
                (6 * index, 0): coefficient
                for index, coefficient in enumerate(COEFFICIENTS)
                if coefficient
            },
        )
        assert endpoint * z == 3 * owner

        h = sp.zeros(1, endpoint.rows)
        for index, coefficient in enumerate(COEFFICIENTS):
            h[0, index] = coefficient
        lowest = sp.zeros(1, endpoint.rows)
        lowest[0, constant_index] = 1
        qrow = h - lowest
        assert qrow * owner == sp.zeros(1, 1)
        residual = sp.Matrix(qrow * endpoint)
        assert all(int(value) % 3 == 0 for value in residual)
        correction = residual / 3
        assert all(value.q == 1 for value in correction)
        assert correction * z == sp.zeros(1, 1)

        # Matrix-free verification of P M=M S, where
        # P=I+E*qrow and S=I+z*correction.
        left_correction = owner * residual
        right_correction = (endpoint * z) * correction
        assert left_correction == right_correction
        assert qrow * owner == sp.zeros(1, 1)  # det(P)=1 and P(E)=E
        assert correction * z == sp.zeros(1, 1)  # det(S)=1 and S(z)=z

        values = [abs(int(value)) for value in correction if value]
        ledgers[window] = (
            len(values), max(values, default=0), sum(values)
        )
        semantic_rows[window] = semantic_row(
            window, rows, labels, a1, correction
        )

    assert ledgers[0] == (24, 18, 168)
    for window in range(1, 5):
        assert ledgers[window] == (40, 18, 232)
    for window in range(2, 5):
        assert semantic_rows[window] == semantic_rows[1]
    assert set(semantic_rows[0]).issubset(set(semantic_rows[1]))
    assert all(entry[0] == "R" and entry[1] == 0 for entry in semantic_rows[1])

    report = (
        ROOT / "T4-RELATIVE-DROC-UNIMODULAR-EXTENSION-AUDIT.md"
    ).read_text(encoding="utf-8")
    required = (
        "RELATIVE DROC BLOCK CRITERION                            qM IN aZ",
        "ACTUAL FINITE q=0..4 DIVISIBILITY BY 3                  PROVED",
        "FIRST SIX TOTAL ROWS EQUAL ROY HALO ROWS                NOT TYPED",
        "ACTUAL SAME-OBJECT DROC                                 OPEN",
        "P M=M S_rel",
    )
    for marker in required:
        assert marker in report, marker

    print("T4_RELATIVE_DROC_UNIMODULAR_EXTENSION=PASS")
    print("NECESSARY_SUFFICIENT_BLOCK_CONDITION=qM_in_aZ")
    print("MINIMAL_MOD3_COUNTEREXAMPLE=True")
    print("ACTUAL_WINDOWS_SCANNED=(0,1,2,3,4)")
    print("ACTUAL_FINITE_DIVISIBILITY_BY_3=True")
    print("OWNER_E_FIXED=True")
    print("CERTIFICATE_z_FIXED=True")
    print("PREFIX_COMPATIBLE_SEMANTIC_CORRECTION=True")
    print("CORRECTION_LEDGER_Q_GE_1=(nnz40,max18,l1_232)")
    print("ROY_ROW_ACTUAL_LABEL_IDENTIFICATION=NOT_TYPED")
    print("ARBITRARY_RELATION_ALL_WINDOW_RELATIVE_DROC=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
