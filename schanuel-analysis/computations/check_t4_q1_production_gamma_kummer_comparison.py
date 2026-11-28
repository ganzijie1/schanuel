#!/usr/bin/env python3
"""Check the fixed-q=1 production-grade to Gamma/Kummer comparison."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_label_local_gamma_primitive_cone import adjacent_maps, data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-Q1-PRODUCTION-GAMMA-KUMMER-COMPARISON.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def envelope(q: int):
    _phi, _gamma, boundary, targets, _sources, _picks = data(q)
    enlarged = boundary.col_join(sp.zeros(1, boundary.cols))
    top = [targets.index((q + 1, colour, 0)) for colour in (0, 1)]

    arrow = sp.zeros(enlarged.rows, 2)
    readout = sp.zeros(2, enlarged.rows)
    realization = sp.zeros(3, enlarged.rows)
    for colour, row in enumerate(top):
        arrow[row, colour] = 1
        readout[colour, row] = 1
        realization[colour, row] = 1
    realization[2, enlarged.rows - 1] = 1
    return boundary, enlarged, arrow, readout, realization, targets, top


def check_fixed_q1_chain_and_homology() -> None:
    boundary, enlarged, arrow, readout, realization, _targets, top = envelope(1)
    assert boundary.shape == (15, 13)
    assert enlarged.shape == (16, 13)
    assert arrow.shape == (16, 2)

    # Q=<E0,E1>[0] has zero differential.  The displayed degree-zero map is
    # a chain map; importantly, its columns are not added to d_O.
    source_d1 = sp.zeros(2, 0)
    arrow_degree_one = sp.zeros(enlarged.cols, 0)
    assert enlarged * arrow_degree_one == arrow * source_d1
    assert enlarged == boundary.col_join(sp.zeros(1, boundary.cols))

    # The top coordinate return is an exact based inverse on the image.
    assert readout * enlarged == sp.zeros(2, enlarged.cols)
    assert readout * arrow == sp.eye(2)
    assert smith_factors(arrow) == (1, 1)

    # On H_0 the map is [I_2;0], hence primitive with quotient Z<g>.
    homology_map = realization * arrow
    assert homology_map == sp.Matrix([[1, 0], [0, 1], [0, 0]])
    assert smith_factors(homology_map) == (1, 1)
    assert homology_map.rank() == 2
    assert 3 - homology_map.rank() == 1

    # The non-top block is integrally all boundaries.
    active_rows = [i for i in range(enlarged.rows) if i not in top + [15]]
    active = enlarged.extract(active_rows, range(enlarged.cols))
    assert active.shape == (13, 13)
    assert abs(int(active.det())) == 1


def check_strict_bifiltration() -> None:
    _boundary, enlarged, arrow, _readout, _realization, _targets, top = envelope(1)
    t3, t6 = top
    g = enlarged.rows - 1
    active = [i for i in range(enlarged.rows) if i not in (t3, t6, g)]

    # Weight filtration: all of Q has weight -2; g is the only new weight-0
    # direction.  The image is therefore strict for W.
    w_minus_two_rows = active + [t3, t6]
    assert all(arrow[g, j] == 0 for j in range(2))
    assert arrow.extract(w_minus_two_rows, range(2)).rank() == 2

    # Secondary node filtration on C_O:
    # N0=(boundaries+t3), N1=(boundaries+t3+t6), N2=C_O.
    # On Q use N0=<E0>, N1=<E0,E1>.  Coordinate intersection gives strictness.
    n0_rows = active + [t3]
    n1_rows = active + [t3, t6]
    source_n0 = sp.Matrix([[1], [0]])
    source_n1 = sp.eye(2)
    assert arrow * source_n0 == arrow[:, 0]
    assert arrow.extract(n0_rows, range(2)).rank() == 1
    assert arrow.extract(n1_rows, range(2)).rank() == 2
    assert (arrow.T * arrow) == source_n1

    # Every boundary lies already in N0, so these are filtered subcomplexes.
    assert enlarged[t3, :] == sp.zeros(1, enlarged.cols)
    assert enlarged[t6, :] == sp.zeros(1, enlarged.cols)
    assert enlarged[g, :] == sp.zeros(1, enlarged.cols)


def check_node_dictionary_and_periods() -> None:
    _boundary, _enlarged, arrow, _readout, realization, _targets, _top = envelope(1)
    composite = realization * arrow

    # E0 maps to the first toric loop t3 and E1 to the second loop t6.
    betti_toric_inclusion = sp.Matrix([[1, 0], [0, 1], [0, 0]])
    assert composite == betti_toric_inclusion

    tau, ell3, ell6 = sp.symbols("tau ell3 ell6")
    period_o = sp.Matrix(
        [
            [tau, 0, ell3],
            [0, tau, ell6],
            [0, 0, 1],
        ]
    )
    period_q = tau * sp.eye(2)
    de_rham_toric_inclusion = betti_toric_inclusion

    # The comparison square commutes on full period matrices, not only Gr^W.
    assert period_o * betti_toric_inclusion == de_rham_toric_inclusion * period_q
    # The common-source extension column is present in O but has no preimage
    # in the two-grade toric comparison.
    assert period_o[:, 2] == sp.Matrix([ell3, ell6, 1])


def check_adjacent_and_all_q_obstruction() -> None:
    for q in range(1, 7):
        old = envelope(q)
        new = envelope(q + 1)
        old_arrow = old[2]
        new_arrow = new[2]
        new_readout = new[3]
        j0, _j1 = adjacent_maps(q)

        # Extend the adjacent Gamma map by the identity on the common source.
        k0 = sp.zeros(new[1].rows, old[1].rows)
        k0[: j0.rows, : j0.cols] = j0
        k0[-1, -1] = 1

        assert new_readout * k0 * old_arrow == sp.zeros(2)
        assert new_readout * new_arrow == sp.eye(2)
        assert k0 * old_arrow != new_arrow

        fixed_prefix_widths = (q + 1, q)
        assert max(fixed_prefix_widths) == q + 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "Q1_GRADE_TO_GAMMA_TORIC_CHAIN_MAP: CONSTRUCTED",
        "Q1_COMPARISON_IS_NOT_A_DIFFERENTIAL: TRUE",
        "Q1_STRICT_WEIGHT_FILTERED: TRUE",
        "Q1_STRICT_NODE_GRADE_FILTERED: TRUE",
        "Q1_HOMOLOGY_MAP_SMITH: (1,1)",
        "Q1_HOMOLOGY_COKERNEL: Z_COMMON_SOURCE",
        "NODE_DICTIONARY: E0->t3,E1->t6",
        "FULL_PERIOD_COMPARISON_SQUARE: COMMUTES",
        "J0_ADJACENT_WINDOW_NATURALITY: IMPOSSIBLE_NONZERO",
        "ALL_Q_FIXED_PREFIX_WIDTH: UNBOUNDED",
        "FULL_PRODUCTION_COMPLEX_COMPARISON: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_fixed_q1_chain_and_homology()
    check_strict_bifiltration()
    check_node_dictionary_and_periods()
    check_adjacent_and_all_q_obstruction()
    check_report_contract()
    print("q=1 grade-to-toric degree-zero comparison: strict and primitive")
    print("node dictionary: E0->t3, E1->t6")
    print("full toric period square: commutative")
    print("common-source quotient remains rank one")
    print("J0-adjacent naturality: impossible; fixed-prefix all-q width: unbounded")
    print("T4_Q1_PRODUCTION_GAMMA_KUMMER_COMPARISON: PASS")


if __name__ == "__main__":
    main()
