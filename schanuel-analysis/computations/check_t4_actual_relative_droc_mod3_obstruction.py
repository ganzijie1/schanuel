#!/usr/bin/env python3
"""Low-memory audit of the actual relative-DROC mod-three obstruction."""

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
from check_t4_actual_r2_b3_direct_target_relative_droc import (  # noqa: E402
    REPAIRED,
    certificate,
    direct_b3_rows,
    row_ledger,
    semantic,
)
from check_t4_relative_droc_unimodular_extension import (  # noqa: E402
    semantic_row,
)


def divisible_by_three(row: sp.MatrixBase) -> bool:
    return all(int(value) % 3 == 0 for value in row)


def main() -> None:
    # Column-extension lemma: once the old obstruction vanishes, the only
    # new obstruction is the reduction of q on the attached collar columns.
    m0 = sp.Matrix([[3, 0], [0, 3], [0, 0]])
    q = sp.Matrix([[0, 1, 0]])
    good_collar = sp.Matrix([[1], [3], [7]])
    bad_collar = sp.Matrix([[1], [1], [7]])
    assert divisible_by_three(q * m0)
    assert divisible_by_three(q * m0.row_join(good_collar))
    assert not divisible_by_three(q * m0.row_join(bad_collar))
    assert divisible_by_three(q * good_collar)
    assert not divisible_by_three(q * bad_collar)

    literal_semantics = {}
    literal_ledgers = {}
    for window in range(5):
        rows, labels, _, a1, _, endpoint = build_endpoint(window)
        constant_index = rows.index((0, 0, 0))
        owner = sp.SparseMatrix(endpoint.rows, 1, {(constant_index, 0): 1})
        z = certificate(endpoint.cols)
        assert endpoint * z == 3 * owner

        h = sp.zeros(1, endpoint.rows)
        for index, coefficient in enumerate(COEFFICIENTS):
            h[0, index] = coefficient
        lam = sp.zeros(1, endpoint.rows)
        lam[0, constant_index] = 1
        qrow = h - lam
        assert qrow * owner == sp.zeros(1, 1)
        residual = sp.Matrix(qrow * endpoint)
        assert divisible_by_three(residual)
        correction = residual / 3
        assert correction * z == sp.zeros(1, 1)
        literal_ledgers[window] = row_ledger(correction)
        literal_semantics[window] = semantic_row(
            window, rows, labels, a1, correction
        )

    assert literal_ledgers == {
        0: (24, 18, 168),
        1: (40, 18, 232),
        2: (40, 18, 232),
        3: (40, 18, 232),
        4: (40, 18, 232),
    }
    assert set(literal_semantics[0]).issubset(set(literal_semantics[1]))
    for window in range(2, 5):
        assert literal_semantics[window] == literal_semantics[1]

    repaired_ledgers = {}
    repaired_semantics = {}
    repaired_q = sp.Matrix([[0, 2, -3, 0, -2, 1]])
    repaired_h = sp.Matrix([REPAIRED])
    expected_owner = sp.Matrix([1, 0, 0, -14, -28, -56])
    assert (repaired_h * expected_owner)[0] == 1
    assert repaired_q * expected_owner == sp.zeros(1, 1)

    for window in range(5):
        _, labels, _, _, _, endpoint = build_endpoint(window)
        z = certificate(endpoint.cols)
        packet, _ = direct_b3_rows(labels, endpoint.cols)
        assert packet * z == 3 * expected_owner
        residual = sp.Matrix(repaired_q * packet)
        assert divisible_by_three(residual)
        correction = residual / 3
        assert correction * z == sp.zeros(1, 1)
        repaired_ledgers[window] = row_ledger(correction)
        repaired_semantics[window] = semantic(correction, labels)

    for window in range(5):
        nnz, height, l1 = repaired_ledgers[window]
        assert nnz == 12 * (window + 1)
        assert height == 36 * 3**window
        assert l1 == 240 * 3**window - 80
    for window in range(1, 5):
        assert set(repaired_semantics[window - 1]).issubset(
            set(repaired_semantics[window])
        )

    report = (
        ROOT / "T4-ACTUAL-RELATIVE-DROC-MOD3-OBSTRUCTION-AUDIT.md"
    ).read_text(encoding="utf-8")
    required = (
        "RELATIVE-DROC OBSTRUCTION CLASS                         omega_3(q)=[qM]",
        "COLUMN-EXTENSION COLLAR CRITERION                       qA=0 mod 3",
        "FIXED GLOBAL RESOLUTION IMPLIES PRODUCTION CONGRUENCE   NO",
        "LITERAL ACTUAL CANDIDATE q=0..4                        PASSES",
        "DIRECT B3 REPAIRED CANDIDATE q=0..4                    PASSES",
        "ARBITRARY-WINDOW SAME-OBJECT ROY ATTACHMENT             OPEN",
        "SCHANUEL PROVED                                        FALSE",
    )
    for marker in required:
        assert marker in report, marker

    print("T4_ACTUAL_RELATIVE_DROC_MOD3_OBSTRUCTION=PASS")
    print("OBSTRUCTION_CLASS=qm_mod_3")
    print("COLUMN_EXTENSION_CRITERION=qA_zero_mod_3")
    print("LITERAL_WINDOWS_SCANNED=(0,1,2,3,4)")
    print("LITERAL_COLLAR_OBSTRUCTION_Q_GE_1=ZERO")
    print("DIRECT_B3_REPAIRED_WINDOWS_SCANNED=(0,1,2,3,4)")
    print("DIRECT_B3_REPAIRED_CONGRUENCE=True")
    print("DIRECT_B3_REPAIRED_MAX_HEIGHT_FORMULA_CHECKED=36_times_3_pow_q")
    print("FIXED_GLOBAL_RESOLUTION_FORCES_PRODUCTION_CONGRUENCE=False")
    print("ARBITRARY_WINDOW_SAME_OBJECT_ATTACHMENT=False")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
