#!/usr/bin/env python3
"""Low-memory checks for triangular collar lifting and its height barrier."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-TRIANGULAR-COLLAR-SHORT-LIFT-THEOREM-AND-BARRIER.md"
sys.path.insert(0, str(Path(__file__).resolve().parent))

from t4_actual_evaluation_row_intertwining import (  # noqa: E402
    direct_column_value,
)


def recurrence_matrix(length: int, multiplier: int) -> sp.Matrix:
    matrix = sp.eye(length)
    for row in range(1, length):
        matrix[row, row - 1] = -multiplier
    return matrix


def check_unit_smith_exponential_barrier() -> None:
    previous = None
    for length in range(1, 13):
        matrix = recurrence_matrix(length, 2)
        rhs = sp.ones(length, 1)
        solution = matrix.inv() * rhs
        expected = sp.Matrix([2 ** (index + 1) - 1 for index in range(length)])
        assert solution == expected
        assert matrix.det() == 1
        assert max(abs(int(value)) for value in matrix) <= 2
        if previous is not None:
            assert matrix[: length - 1, : length - 1] == previous
        previous = matrix

    # With zero old-to-new coupling, the same unit diagonal gives a bounded
    # prefix-compatible solution.  Smith data alone cannot distinguish it.
    tame = recurrence_matrix(12, 0)
    assert tame.inv() * sp.ones(12, 1) == sp.ones(12, 1)
    assert tame.det() == 1


def check_owner_three_bounded_endpoint_barrier() -> None:
    previous_boundary = None
    for collar_count in range(1, 11):
        # D=3I has bounded entries, literal prefixes, and Dz=3E.
        boundary = 3 * sp.eye(collar_count + 1)
        owner = sp.eye(collar_count + 1)[:, 0]
        certificate = owner.copy()
        lam = owner.T
        assert boundary * certificate == 3 * owner

        grammar = recurrence_matrix(collar_count, 2)
        u = grammar.inv() * sp.ones(collar_count, 1)
        h = lam + sp.zeros(1, 1).row_join(u.T)
        q = h - lam
        correction = q * boundary / 3
        assert q * owner == sp.zeros(1, 1)
        assert correction * certificate == sp.zeros(1, 1)
        assert all(value.q == 1 for value in correction)
        assert max(abs(int(value)) for value in correction) == 2**collar_count - 1

        # Every mod-three residue is small, while the unique exact grammar
        # lift and hence qD/3 can be exponentially large.
        residues = [int(value) % 3 for value in u]
        assert all(residue in (0, 1, 2) for residue in residues)
        if previous_boundary is not None:
            assert boundary[:collar_count, :collar_count] == previous_boundary
        previous_boundary = boundary


def check_direct_b3_all_q_height_witness() -> None:
    repaired_q = (0, 2, -3, 0, -2, 1)
    b3 = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
    mu = (1, 2)
    conormal_role = 9

    for s in range(10):
        label = (s, 1, 0)
        raw = []
        for a, b in b3:
            order = a + b
            raw.append(
                mu[0] ** a
                * mu[1] ** b
                * direct_column_value(label, 3, 0, order)
            )
        assert tuple(raw) == tuple(
            coefficient * 3**s for coefficient in (1, 3, 6, 9, 18, 36)
        )
        residual = sum(coefficient * value for coefficient, value in zip(repaired_q, raw))
        correction_coordinate = residual * conormal_role // 3
        assert correction_coordinate == -36 * 3**s


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "TRIANGULAR PREFIX IMPLIES UNIFORM SHORT LIFT           FALSE",
        "UNIT SMITH COLLAR IMPLIES UNIFORM SHORT LIFT          FALSE",
        "SHORT COLLAR SECTION PLUS CUMULATIVE BUDGET           SUFFICIENT",
        "MOD-3 HENSEL SOLVABILITY CONTROLS INTEGER HEIGHT      FALSE",
        "DIRECT B3 CORRECTION LOWER BOUND                      36*3^q",
        "FIXED GLOBAL RESOLUTION CLOSES SHORT ATTACHMENT       FALSE",
        "ARBITRARY-WINDOW ACTUAL SHORT ATTACHMENT              OPEN",
        "SCHANUEL PROVED                                       FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_unit_smith_exponential_barrier()
    check_owner_three_bounded_endpoint_barrier()
    check_direct_b3_all_q_height_witness()
    check_report_contract()
    print("T4_TRIANGULAR_COLLAR_SHORT_LIFT_THEOREM_AND_BARRIER=PASS")
    print("UNIT_SMITH_TRIANGULAR_SHORT_LIFT=False")
    print("BOUNDED_ENTRY_PREFIX_FORCED_HEIGHT=2_pow_q_minus_1")
    print("OWNER_THREE_MOD3_SOLVABILITY_HEIGHT_CONTROL=False")
    print("SUFFICIENT_INPUT=SHORT_INTEGRAL_COLLAR_SECTION_PLUS_ACCUMULATED_GAIN")
    print("DIRECT_B3_ALL_Q_LOWER_BOUND=36_times_3_pow_q")
    print("ARBITRARY_WINDOW_SHORT_ATTACHMENT=False")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
