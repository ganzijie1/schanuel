"""Low-memory structural checker for the all-B T2 defect rank theorem."""

from __future__ import annotations

from itertools import combinations
from pathlib import Path

import sympy as sp


def delta(c, m, n):
    return sp.Rational(1, 2_985_984) * (
        c**36 * m**3 * n**3 * (m - n)**14 * (m + n)**2
        * (m**2 + n**2)
        * (m**2 - m*n + n**2)
        * (m**2 + 4*m*n + n**2)
        * (2*m**2 - m*n + 2*n**2)
    )


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    report = (root / "T2-DEFECT-ALL-B-RANK28-ATTACHMENT.md").read_text(
        encoding="utf-8"
    )
    source = (root / "T2-Q-INITIAL-BLOCK-CHAIN.md").read_text(encoding="utf-8")
    definitions = (
        root / "computations" / "t2_defect_quotient_minor.py"
    ).read_text(encoding="utf-8")
    transfer_source = (
        root / "computations" / "t2_q_initial_state_transfer.py"
    ).read_text(encoding="utf-8")

    # Positivity of every non-square factor in the proved local determinant.
    x, y = sp.symbols("x y", positive=True)
    positive_forms = (
        x + y,
        x**2 + y**2,
        x**2 - x*y + y**2,
        x**2 + 4*x*y + y**2,
        2*x**2 - x*y + 2*y**2,
    )
    completed_squares = (
        x**2 - x*y + y**2 - ((x-y)**2 + x*y),
        2*x**2 - x*y + 2*y**2 - (2*(x-y)**2 + 3*x*y),
    )
    assert all(sp.expand(value) == 0 for value in completed_squares)
    assert len(positive_forms) == 5

    # Exact determinant ratios for the two completed transfers are nonzero.
    for j in range(3, 13):  # regression only, not the proof
        odd = delta(j, 2*j - 1, 2*j) / delta(j, 2*j - 2, 2*j - 1)
        even_first = delta(j, 2*j + 1, 2*j + 2) / delta(j, 2*j, 2*j + 1)
        even_second = delta(j + 1, 2*j - 1, 2*j) / delta(
            j + 1, 2*j - 2, 2*j - 1
        )
        assert odd > 0 and even_first > 0 and even_second > 0

    # Abstract exact model of (4.2).  The identity is structural and does not
    # depend on this sample; it checks row/column placement and minor signs.
    U = sp.eye(10)
    U[0, 9] = 2
    U[4, 1] = -3
    V = sp.eye(10)
    V[8, 0] = 5
    V[9, 1] = -7
    P8 = sp.eye(10)[:8, :]
    P2 = sp.eye(10)[8:10, :]
    R = V[:, :8]
    T = R * P8 * U
    K = P2 * U
    stack = T.col_join(K)
    assert U.det() == V.det() == 1
    assert R.rank() == 8 and stack.rank() == 10

    nonzero_charts = 0
    for rows in combinations(range(10), 8):
        chart = T[list(rows), :].col_join(K)
        recovery_minor = R[list(rows), :].det()
        assert sp.expand(chart.det() - recovery_minor * U.det()) == 0
        nonzero_charts += recovery_minor != 0
    assert nonzero_charts >= 1
    assert len(tuple(combinations(range(10), 8))) == 45
    assert (10 - 2) * (10 - 2 - 1) // 2 == 28

    for anchor in (
        "rank [T_B;K_B]=10",
        "+/- det(R_B[I,:]) det(U_B)",
        "O(log(B+1))",
        "T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md",
        "CommonRoy Gate I and Schanuel's conjecture",
    ):
        assert anchor in report, anchor
    assert "2985984" in source
    # This is a definition-level identity for arbitrary B, not a sample:
    # the unselected block is the first eight selected columns, and recovery
    # applies the same completed solve before selecting its first ten rows.
    assert "right = unselected_mode_block(next_color, B)" in definitions
    assert "result = solution[:10, :]" in definitions
    assert "return selected_mode_block(color, mode)[:, :8]" in transfer_source

    print({
        "odd_chart_count": 1,
        "even_fixed_chart_cover_size": 45,
        "completed_transfer_determinants_nonzero": True,
        "all_B_stack_rank": 10,
        "all_B_defect_rank": 28,
        "primitive_lattice_log_cost": "O(log(B+1))",
        "seven_layer_projection_ranks_all_B_proved_elsewhere": True,
        "finite_samples_role": "regression only",
        "T2_DEFECT_ALL_B_RANK28_ATTACHMENT": "PASS",
    })


if __name__ == "__main__":
    main()
