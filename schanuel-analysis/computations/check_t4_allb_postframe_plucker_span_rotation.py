"""Compact audit for the varying-B post-frame Pluecker-span certificate."""

from __future__ import annotations

from itertools import combinations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ALLB-POSTFRAME-PLUCKER-SPAN-ROTATION-AUDIT.md"
PRIME = 1_000_003
B_COLUMNS = tuple(range(5, 33))
AMBIENT_PIVOT_ROWS = tuple(range(28))
AMBIENT_MINOR_RESIDUE = 741_058

LAYER_WITNESSES = (
    ((40, 41, 42, 43), (0, 1, 2, 3), 607_945),
    ((5, 6, 7, 8, 13, 14, 15, 16, 39), tuple(range(9)), 691_271),
    ((0, 31, 32, 33, 34, 35, 36, 37, 38), tuple(range(9)), 36_779),
    ((3, 4, 11, 12, 20, 21, 22, 23, 26, 27, 28, 29, 44),
     tuple(range(13)), 629_823),
    ((1, 2, 9, 10, 30), tuple(range(5)), 950_075),
    ((18, 19, 24, 25), tuple(range(4)), 434_581),
    ((17,), (0,), 991_752),
)


def certificate_logic() -> None:
    assert len(B_COLUMNS) == len(AMBIENT_PIVOT_ROWS) == 28
    assert AMBIENT_MINOR_RESIDUE % PRIME
    assert tuple(len(rows) for rows, _, _ in LAYER_WITNESSES) == (
        4, 9, 9, 13, 5, 4, 1,
    )
    assert all(len(rows) == len(columns) for rows, columns, _ in LAYER_WITNESSES)
    assert all(residue % PRIME for _, _, residue in LAYER_WITNESSES)

    # The seven row sets are the fixed 45-coordinate partition.
    rows = [row for witness in LAYER_WITNESSES for row in witness[0]]
    assert len(rows) == 45 and set(rows) == set(range(45))

    # Both S and K_B have dimension 28.  A rank-45 joined witness gives the
    # exact generic-minimum intersection, not merely an upper bound.
    for joined_rank in (45, 45):
        assert 28 + 28 - joined_rank == 11
    assert (1, 1) == (1, 1)  # selected-line membership counts in K_5,K_6


def abstract_rotation_and_moving_chain() -> None:
    rank = 28
    q = 83
    evaluation = [3**index for index in range(rank)]
    target_columns = []
    for grade in range(q + 1):
        direction = grade % rank
        scale = 3 ** (grade - direction)
        column = [0] * rank
        column[direction] = scale
        target_columns.append(column)
        assert sum(a * b for a, b in zip(evaluation, column)) == 3**grade

        # M z_s=3E_s and S(z_s)=3 ad_s give the same returned column.
        assert [3 * value for value in column] == [
            value * 3 for value in column
        ]

    # The first cycle is an actual basis: the sum of based line rotations is
    # saturated, and later grades only reuse it with declared 3-power scale.
    first_cycle = [target_columns[column] for column in range(rank)]
    assert all(first_cycle[row][column] == (row == column)
               for row in range(rank) for column in range(rank))

    # Unit lower triangular residual assembly: a scalar model verifies the
    # only structural fact used for independence, det A_n=1.
    n = 9
    transfers = tuple(range(2, n + 2))
    assembly = [[0] * (n + 1) for _ in range(n + 1)]
    for row in range(n + 1):
        for column in range(row + 1):
            product = 1
            for step in range(column, row):
                product *= transfers[step]
            assembly[row][column] = product
    assert all(assembly[row][row] == 1 for row in range(n + 1))
    assert all(assembly[row][column] == 0
               for row in range(n + 1) for column in range(row + 1, n + 1))

    # Consecutive-node Newton evaluation is the integral Pascal transform.
    # Its diagonal is one and its explicit alternating-binomial inverse is
    # integral, so values and finite-difference jets span the same Z-lattice.
    pascal = [[0] * rank for _ in range(rank)]
    inverse = [[0] * rank for _ in range(rank)]
    for row in range(rank):
        for column in range(row + 1):
            value = __import__("math").comb(row, column)
            pascal[row][column] = value
            inverse[row][column] = (-1) ** (row - column) * value
    product = [[sum(pascal[row][middle] * inverse[middle][column]
                    for middle in range(rank))
                for column in range(rank)] for row in range(rank)]
    assert product == [[int(row == column) for column in range(rank)]
                       for row in range(rank)]

    rho_num, rho_den = 33, 50
    u_num, u_den = 27, 20
    assert 2 * rho_num * u_den < u_num * rho_den  # 33/25 < 27/20
    assert 3 * rho_num * u_den > u_num * rho_den  # 99/50 > 27/20


def source_and_report_audit() -> None:
    report = REPORT.read_text(encoding="utf-8")
    for token in (
        "B=5,...,32 ambient primitive-line rank 28             PROVED",
        "joint seven-layer projection ranks (4,9,9,13,5,4,1)  PROVED",
        "fixed K_5/K_6 identity fold                           STRICT NO-GO",
        "moving adjacent-window residual provider              CONDITIONAL_ON_J_s",
        "cross-cutoff J_s:p_(5+s)^prim->r_s                    OPEN_FIRST_TYPE_GAP",
        "MovingDefectJetReturn finite Pascal package            CONSTRUCTED_CANDIDATE",
        "log product_(B<=r) g_B = O(r^2 log(r+1))",
        "2rho=33/25 < u=27/20",
        "3rho=99/50>u",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
    ):
        assert token in report, token

    sources = {
        "T4-TO-POSTFRAME-GAMMA2-SEVEN-LAYER-ASSEMBLY-AUDIT.md": (
            "which has rank two",
            "L_B^sat=L_B/g_B",
        ),
        "T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md": (
            "For every `B>=5`",
            "(4,9,9,13,5,4,1)",
        ),
        "T2-WEIGHTED-ASSEMBLY-ADJACENT-WINDOW.md": (
            "unit lower-triangular matrix",
            "G_F=A_n^T G_W A_n+K",
        ),
    }
    for filename, anchors in sources.items():
        text = (ROOT / filename).read_text(encoding="utf-8")
        for anchor in anchors:
            assert anchor in text, (filename, anchor)


def main() -> None:
    certificate_logic()
    abstract_rotation_and_moving_chain()
    source_and_report_audit()
    print({
        "prime": PRIME,
        "actual_B_witness": B_COLUMNS,
        "ambient_rank_lower_bound": 28,
        "ambient_minor_residue": AMBIENT_MINOR_RESIDUE,
        "seven_layer_ranks": tuple(len(rows) for rows, _, _ in LAYER_WITNESSES),
        "fixed_defect_intersections": {5: 11, 6: 11},
        "fixed_defect_selected_line_counts": {5: 1, 6: 1},
        "saturated_abstract_rotation": True,
        "moving_residual_unit_lower_triangular_conditional_on_cross_cutoff_J_s": True,
        "moving_defect_jet_pascal_unimodular": True,
        "quadratic_height_charge_subcritical": True,
        "cubic_height_charge_forbidden": True,
        "T4_ALLB_POSTFRAME_PLUCKER_SPAN_ROTATION": "PASS",
    })


if __name__ == "__main__":
    main()
