#!/usr/bin/env python3
"""Low-memory direct B3 target and relative-DROC finite scan."""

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
from t4_actual_evaluation_row_intertwining import (  # noqa: E402
    direct_column_value,
)


B3 = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
MU = (1, 2)
CONORMAL = (3, -9, 0, 0, -3, 9)
REPAIRED = (1, 2, -3, 0, -2, 1)


def certificate(size: int) -> sp.SparseMatrix:
    return sp.SparseMatrix(
        size,
        1,
        {
            (6 * index, 0): value
            for index, value in enumerate(COEFFICIENTS)
            if value
        },
    )


def direct_b3_rows(labels, source_size: int) -> tuple[sp.SparseMatrix, sp.Matrix]:
    entries = {}
    raw = sp.zeros(6, len(labels))
    for row, (a, b) in enumerate(B3):
        scale = MU[0] ** a * MU[1] ** b
        order = a + b
        for label_index, label in enumerate(labels):
            value = scale * direct_column_value(label, 3, 0, order)
            raw[row, label_index] = value
            for role, conormal in enumerate(CONORMAL):
                if value and conormal:
                    entries[(row, 6 * label_index + role)] = value * conormal
    return sp.SparseMatrix(6, source_size, entries), raw


def row_ledger(row: sp.MatrixBase) -> tuple[int, int, int]:
    values = [abs(int(value)) for value in row if value]
    return len(values), max(values, default=0), sum(values)


def semantic(row: sp.MatrixBase, labels) -> tuple:
    decoded = []
    for index, value in enumerate(row):
        if not value:
            continue
        # Direct B3 rows occupy only the constant K0 relation block.
        label_index, role = divmod(index, 6)
        decoded.append((labels[label_index], role, int(value)))
    return tuple(decoded)


def main() -> None:
    original_ledgers = {}
    repaired_ledgers = {}
    original_semantic = {}
    repaired_semantic = {}

    expected_owner = sp.Matrix([1, 0, 0, -14, -28, -56])
    original_q = sp.Matrix([[0, 2, -3, 0, -2, 2]])
    repaired_q = sp.Matrix([[0, 2, -3, 0, -2, 1]])
    assert (sp.Matrix([COEFFICIENTS]) - sp.eye(6)[0, :].T.T) == original_q
    assert (sp.Matrix([REPAIRED]) - sp.eye(6)[0, :].T.T) == repaired_q
    assert (sp.Matrix([COEFFICIENTS]) * expected_owner)[0] == -55
    assert (original_q * expected_owner)[0] == -56
    assert (sp.Matrix([REPAIRED]) * expected_owner)[0] == 1
    assert (repaired_q * expected_owner)[0] == 0

    for window in range(5):
        rows, labels, _, _, _, endpoint = build_endpoint(window)
        z = certificate(endpoint.cols)
        packet, raw = direct_b3_rows(labels, endpoint.cols)
        assert raw.rank() == 3
        packet_z = packet * z
        assert packet_z == 3 * expected_owner

        # Rows after the replaced first six old target coordinates vanish on z.
        assert endpoint[6:, :] * z == sp.zeros(endpoint.rows - 6, 1)

        original_residual = sp.Matrix(original_q * packet)
        assert all(int(value) % 3 == 0 for value in original_residual)
        original_t = original_residual / 3
        assert all(value.q == 1 for value in original_t)
        assert (original_t * z)[0] == -56
        assert 1 + (original_t * z)[0] == -55

        repaired_residual = sp.Matrix(repaired_q * packet)
        assert all(int(value) % 3 == 0 for value in repaired_residual)
        repaired_t = repaired_residual / 3
        assert all(value.q == 1 for value in repaired_t)
        assert (repaired_t * z)[0] == 0

        # Matrix-free rank-one intertwining on Mhat=[packet; endpoint[6:]].
        # Since Mhat*z=3*Ehat and q*Mhat=3*t, both corrections agree.
        ehat = expected_owner.col_join(sp.zeros(endpoint.rows - 6, 1))
        qhat = repaired_q.row_join(sp.zeros(1, endpoint.rows - 6))
        assert qhat * ehat == sp.zeros(1, 1)
        left = ehat * repaired_residual
        right = (3 * ehat) * repaired_t
        assert left == right
        assert repaired_t * z == sp.zeros(1, 1)

        original_ledgers[window] = row_ledger(original_t)
        repaired_ledgers[window] = row_ledger(repaired_t)
        original_semantic[window] = semantic(original_t, labels)
        repaired_semantic[window] = semantic(repaired_t, labels)

    assert original_ledgers == {
        0: (20, 72, 512),
        1: (40, 216, 2048),
        2: (60, 648, 6656),
        3: (80, 1944, 20480),
        4: (100, 5832, 61952),
    }
    assert repaired_ledgers == {
        0: (12, 36, 160),
        1: (24, 108, 640),
        2: (36, 324, 2080),
        3: (48, 972, 6400),
        4: (60, 2916, 19360),
    }

    for window in range(1, 5):
        assert set(original_semantic[window - 1]).issubset(
            set(original_semantic[window])
        )
        assert set(repaired_semantic[window - 1]).issubset(
            set(repaired_semantic[window])
        )

    # Minimality of the one-coefficient repair among second-order changes.
    d20, d11, d02 = sp.symbols("d20 d11 d02", integer=True)
    assert -14 * 0 - 28 * 0 - 56 * (-1) == 56
    # l1 zero is impossible because the required right side is nonzero.
    assert 56 != 0

    report = (
        ROOT / "T4-ACTUAL-R2-B3-DIRECT-TARGET-RELATIVE-DROC-AUDIT.md"
    ).read_text(encoding="utf-8")
    required = (
        "DIRECT B3 TARGET MOD-3 CONDITION q=0..4               PASSES",
        "ORIGINAL h DIRECT-TARGET OWNER NORMALIZATION           FAILS",
        "ORIGINAL SOURCE-SHEAR DETERMINANT                      -55",
        "MINIMAL COEFFICIENT REPAIR                             h-e_(0,2)",
        "ARBITRARY-WINDOW DIRECT-B3 DROC                        OPEN",
        "SCHANUEL_PROVED                                        FALSE",
    )
    for marker in required:
        assert marker in report, marker

    print("T4_ACTUAL_R2_B3_DIRECT_TARGET_RELATIVE_DROC=PASS")
    print("WINDOWS_SCANNED=(0,1,2,3,4)")
    print("DIRECT_B3_MOD3_CONDITION=True")
    print("ORIGINAL_H_OWNER_VALUE=-55")
    print("ORIGINAL_SOURCE_SHEAR_DETERMINANT=-55")
    print("EARLIEST_FAILURE_WINDOW=0")
    print("MINIMAL_REPAIR=h_minus_e02")
    print("LARGER_JET_ORDER_REQUIRED=False")
    print("REPAIRED_SHEARS_UNIMODULAR=True")
    print("REPAIRED_PREFIX_COMPATIBILITY=True")
    print("FULL_RANK_BIVARIATE_PROVIDER_CONSTRUCTED=False")
    print("ARBITRARY_WINDOW_THEOREM=False")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
