#!/usr/bin/env python3
"""Exact typed mixed-corner closure for the stabilized q=2 packet."""

from pathlib import Path

import sympy as sp

from check_commonroy_q2_indexed_stabilized_mode_frame import indexed_data
from check_commonroy_q2_quotient_stabilization import integral_kernel, smith_factors


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-TYPED-MIXED-CORNER-CLOSURE.md"


def build_corner():
    _, _, _, maps, lowerings, levels, relation = indexed_data()
    lowering = lowerings[0]

    d0 = sp.zeros(5, 12)
    d1 = sp.zeros(5, 12)
    d0[0, 0] = d1[0, 1] = 1
    d0[1, 4], d1[1, 5] = 1, 2
    d0[2, 8] = 1
    d0[3, 3] = 1
    d0[4, 7] = 1

    target_lowering = sp.zeros(5)
    target_lowering[0, 1] = -1
    target_lowering[1, 2] = -4
    target_lowering[3, 4] = -2
    target_levels = [0, 1, 2, 1, 2]
    return maps, lowering, levels, relation, (d0, d1), target_lowering, target_levels


def main():
    maps, lowering, levels, relation, corners, target_lowering, target_levels = build_corner()
    d0, d1 = corners

    assert d0 * lowering == target_lowering * d0
    assert d1 * lowering == target_lowering * d1
    assert target_lowering.rank() == 3
    assert target_lowering ** 3 == sp.zeros(5)
    for corner in corners:
        for row in range(5):
            for column in range(12):
                if corner[row, column]:
                    assert target_levels[row] == levels[column]

    enlarged = [maps[0].col_join(d0), maps[1].col_join(d1)]
    gram = enlarged[0].T * enlarged[0] + enlarged[1].T * enlarged[1]
    assert [matrix.rank() for matrix in enlarged] == [11, 10]
    assert gram.rank() == 12
    assert gram.det() == 2288515494
    assert smith_factors(enlarged[0]) == (1,) * 11
    assert smith_factors(enlarged[1]) == (1,) * 7 + (2, 2, 2)
    combined_first_edge = sp.Matrix.vstack(*enlarged)
    assert combined_first_edge.shape == (42, 12)
    assert combined_first_edge.rank() == 12
    assert smith_factors(combined_first_edge) == (1,) * 12

    owner_loss = d0.row_join(d1) * relation
    assert owner_loss.rank() == 4
    assert smith_factors(owner_loss) == (1, 1, 2, 2)
    retained_owner = integral_kernel(owner_loss)
    assert retained_owner.shape == (10, 6)
    assert smith_factors(retained_owner) == (1,) * 6

    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "LOWERING-COMPATIBLE MIXED CORNER, FINITE q=2          CLOSED",
        "WINDOW-COMPATIBLE MIXED CORNER, FINITE q=2            CLOSED",
        "COMBINED POSITIVE FRAME LOWER BOUND                    CLOSED",
        "COMBINED PRIMITIVE INTEGRAL FIRST EDGE                 CLOSED",
        "OLD FIXED OWNER RETAINED                               FALSE",
        "OWNER LOSS SMITH FACTORS                               (1,1,2,2)",
        "COMPATIBLE RATIONAL NEAR-ISOMETRY / HS MOMENT          OPEN",
        "UNIFORM q,N SATURATED OWNER COST                       OPEN",
        "G1 / CRC-1 / GATE I / SCHANUEL                         OPEN",
    ):
        assert token in body, token

    print({
        "new_target_dimension": 5,
        "common_target_lowering_rank": 3,
        "common_target_lowering_nilpotence": 3,
        "enlarged_mode_ranks": [11, 10],
        "gram_determinant": int(gram.det()),
        "combined_first_edge_smith": [1] * 12,
        "owner_loss_rank": owner_loss.rank(),
        "owner_loss_smith": list(smith_factors(owner_loss)),
        "compatible_near_isometry": "OPEN",
        "SCHANUEL_PROVED": False,
    })


if __name__ == "__main__":
    main()
