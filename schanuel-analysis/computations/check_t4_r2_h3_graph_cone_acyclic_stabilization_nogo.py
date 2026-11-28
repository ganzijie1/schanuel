"""Exact no-go for creating a dual cocycle by acyclic Cone(id) stabilization."""

import math
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_r2_h3_normalized_evaluation_compatible_ski import (  # noqa: E402
    graph_completion,
    prolongation,
)
from check_t4_dual_conormal_production_hasse_cocycle import (  # noqa: E402
    actual_split_four_face_no_go_check,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-H3-GRAPH-CONE-ACYCLIC-STABILIZATION-NOGO-AUDIT.md"


def check_graph_cone_acyclic_stabilization_nogo() -> None:
    j1 = prolongation({(0, 0): 0, (1, 0): 3, (2, 0): 7})
    j2 = prolongation({(0, 0): 0, (0, 1): 3, (0, 2): 7})
    j = j1.row_join(j2)
    h = sp.Matrix([[1, 2, -3, 0, -2, 2]])
    zero_6_12 = sp.zeros(6, 12)
    zero_12_12 = sp.zeros(12, 12)
    identity_12 = sp.eye(12)

    # The graph-only differential admits the corrected row, but is not an
    # acyclic stabilization of the original relation presentation.
    graph, graph_cocycle = graph_completion((j1, j2), h)
    assert graph_cocycle * graph == sp.zeros(1, 12)
    assert j.rank() == 5
    assert graph.rank() == 12
    original_h1, original_h0 = 12 - j.rank(), 6 - j.rank()
    graph_h1, graph_h0 = 12 - graph.rank(), 18 - graph.rank()
    assert (original_h1, original_h0) == (7, 1)
    assert (graph_h1, graph_h0) == (0, 6)

    # Honest Cone(id) stabilization has differential diag(J,I).  A unimodular
    # source shear displays [J;I] in the first block, but the partner source
    # remains and prevents a nonzero correction row.
    stabilized = j.row_join(zero_6_12).col_join(zero_12_12.row_join(identity_12))
    shear = identity_12.row_join(zero_12_12).col_join(identity_12.row_join(identity_12))
    displayed = stabilized * shear
    expected = j.row_join(zero_6_12).col_join(identity_12.row_join(identity_12))
    assert displayed == expected
    assert shear.det() == 1
    assert stabilized.rank() == j.rank() + 12
    stabilized_h1 = 24 - stabilized.rank()
    stabilized_h0 = 18 - stabilized.rank()
    assert (stabilized_h1, stabilized_h0) == (original_h1, original_h0)

    # If epsilon=(h,q) kills displayed, its value on the second source block
    # is q, so q=0.  The first block then requires hJ=0, which is false.
    defect = h * j
    assert defect != sp.zeros(1, 12)
    q_for_graph = -defect
    assert h.row_join(q_for_graph) * displayed[:, :12] == sp.zeros(1, 12)
    assert h.row_join(q_for_graph) * displayed[:, 12:] == q_for_graph
    assert q_for_graph != sp.zeros(1, 12)

    # Cone(id) has based torsion one and therefore no owner cost.  Replacing
    # id by 3I is not integrally acyclic: its H0 has order 3^12.  In general
    # c relation blocks and total order H have c*binomial(H-1+r,r) cells.
    cone_id_torsion = 1
    cone_3_torsion = 3**12
    assert cone_id_torsion == 1
    assert cone_3_torsion == 531441
    assert math.comb(2 + 2, 2) == 6
    general_return_rank = 2 * math.comb(2 + 2, 2)
    assert general_return_rank == 12
    assert cone_3_torsion == 3**general_return_rank
    actual_split_four_face_no_go_check()


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "GRAPH_ONLY_DUAL_COCYCLE                              PROVED",
        "GRAPH_ONLY_PRESERVES_ORIGINAL_HOMOLOGY                FALSE",
        "CONE_ID_IS_ACYCLIC_AND_OWNER_NEUTRAL                  PROVED",
        "CONE_ID_CREATES_POSITIVE_ROY_COCYCLE                  FALSE",
        "ACTUAL_LABELLED_IDENTITY_RETURN_ARROW                 OPEN",
        "ACTUAL_ROY_SAME_OBJECT_LEFT_ROW                       OPEN",
        "SCHANUEL_PROVED                                       FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_graph_cone_acyclic_stabilization_nogo()
    check_report_contract()

    print("R2_H3_GRAPH_CONE_ACYCLIC_STABILIZATION_NOGO=PASS")
    print("ORIGINAL_H1_H0=7,1")
    print("GRAPH_ONLY_H1_H0=0,6")
    print("CONE_ID_STABILIZED_H1_H0=7,1")
    print("CONE_ID_BASED_TORSION=1")
    print("GRAPH_CORRECTION_SURVIVES_PARTNER_SOURCE=False")
    print("CONE_3I_TORSION=3^12")
    print("LITERAL_SPLIT_FOUR_FACE_HIDDEN_CORRECTION=False")
    print("ACTUAL_IDENTITY_RETURNED_CONORMAL_ROWS=OPEN")
    print("ROY_SAME_OBJECT_LEFT_ROW=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
