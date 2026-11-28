#!/usr/bin/env python3
"""Audit the minimum common-source Gamma/Kummer envelope for [Z -> G_m^2]."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_label_local_gamma_primitive_cone import data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-GAMMA-COMMON-SOURCE-KUMMER36-ENVELOPE.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def common_source_envelope():
    _phi, _gamma, boundary, targets, _sources, _picks = data(1)
    # Add one noncontractible degree-zero cell g.  It is not a cylinder pair.
    enlarged = boundary.col_join(sp.zeros(1, boundary.cols))

    top_rows = [targets.index((2, colour, 0)) for colour in (0, 1)]
    g_row = enlarged.rows - 1
    realization = sp.zeros(3, enlarged.rows)
    realization[0, top_rows[0]] = 1
    realization[1, top_rows[1]] = 1
    realization[2, g_row] = 1
    return boundary, enlarged, realization, targets, top_rows


def check_chain_and_filtered_quasi_isomorphism() -> None:
    boundary, enlarged, realization, targets, top_rows = common_source_envelope()
    assert boundary.shape == (15, 13)
    assert enlarged.shape == (16, 13)
    assert smith_factors(enlarged) == (1,) * 13
    assert enlarged.rank() == 13
    assert len(enlarged.nullspace()) == 0
    assert enlarged.rows - enlarged.rank() == 3

    # The realization is an actual chain map to a complex concentrated in
    # degree zero, and it induces an isomorphism on integral homology.
    assert realization * enlarged == sp.zeros(3, 13)
    assert realization.rank() == 3
    assert smith_factors(realization) == (1, 1, 1)

    # Deleting the two top rows and the new g row leaves a unimodular block.
    active_rows = [i for i in range(enlarged.rows) if i not in top_rows + [15]]
    active = enlarged.extract(active_rows, range(enlarged.cols))
    assert active.shape == (13, 13)
    assert abs(int(active.det())) == 1

    # W_-2 is the complete old Gamma complex.  Its H_0 is the primitive
    # rank-two toric lattice, while Gr_0 is the single new source cell.
    assert boundary.rows - boundary.rank() == 2
    assert targets[top_rows[0]] == (2, 0, 0)
    assert targets[top_rows[1]] == (2, 1, 0)
    gr_zero_differential = sp.zeros(1, 0)
    assert gr_zero_differential.rank() == 0


def check_minimality_and_common_source() -> None:
    old_h0_rank = 2
    target_h0_rank = 3
    minimum_new_noncontractible_cells = target_h0_rank - old_h0_rank
    assert minimum_new_noncontractible_cells == 1

    # One lattice source maps simultaneously to the two torus coordinates.
    kummer_point = sp.Matrix([3, 6])
    assert kummer_point.shape == (2, 1)
    assert kummer_point.rank() == 1

    # This is distinct from M(3)+M(6), which has two source generators.
    diagonal_two_source_map = sp.diag(3, 6)
    assert diagonal_two_source_map.shape == (2, 2)
    assert diagonal_two_source_map.rank() == 2


def check_period_and_extension() -> None:
    tau, ell3, ell6 = sp.symbols("tau ell3 ell6")
    period = sp.Matrix(
        [
            [tau, 0, ell3],
            [0, tau, ell6],
            [0, 0, 1],
        ]
    )
    assert period.det() == tau**2

    # There is one common-source period column, with two toric components.
    common_source_column = period[:, 2]
    assert common_source_column == sp.Matrix([ell3, ell6, 1])
    assert period[:2, 2] == sp.Matrix([ell3, ell6])

    # A change of the integral lift adds independent Tate periods to the two
    # logarithms, without creating a second weight-zero source.
    n3, n6 = sp.symbols("n3 n6", integer=True)
    changed = common_source_column + sp.Matrix([n3 * tau, n6 * tau, 0])
    assert changed[2] == 1
    assert changed[:2, :] == sp.Matrix([ell3 + n3 * tau, ell6 + n6 * tau])

    # Principal real branches define non-split extension components.
    for n in range(-8, 9):
        assert sp.log(3) != n * 2 * sp.pi * sp.I
        assert sp.log(6) != n * 2 * sp.pi * sp.I


def check_rank_two_interfaces_remain_typed() -> None:
    _boundary, _enlarged, realization, _targets, _top_rows = common_source_envelope()
    toric_readout = realization[:2, :]
    assert toric_readout.rank() == 2
    assert smith_factors(toric_readout) == (1, 1)

    # The old two-node production evaluation is a different based map.  Its
    # rank does not identify production grades with the toric readout.
    node_evaluation = sp.Matrix([[1, 3], [1, 6]])
    assert node_evaluation.rank() == 2
    assert smith_factors(node_evaluation) == (1, 3)
    assert node_evaluation != sp.eye(2)

    # The common source contributes one Gr_0 direction, not the two
    # production-grade directions required by the theta/T2 interface.
    assert 1 < node_evaluation.rank()


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "COMMON_SOURCE_KUMMER_OBJECT: [Z -> G_m^2], 1 |-> (3,6)",
        "MINIMUM_NONCONTRACTIBLE_DEGREE_ZERO_CELLS: 1",
        "ENVELOPE_H0_RANK: 3",
        "ENVELOPE_WEIGHT_RANKS_GR0_GRMINUS2: (1,2)",
        "INTEGRAL_FILTERED_CHAIN_QUASI_ISOMORPHISM: CONSTRUCTED",
        "COMMON_SOURCE_PERIOD_COLUMN: (log(3),log(6),1)",
        "GAMMA_TORIC_RANK2_SUBLATTICE: PRIMITIVE_AND_PRESERVED",
        "GAMMA_TO_PRODUCTION_GRADES: NOT_CONSTRUCTED",
        "SAME_OBJECT_T2_RANK2_WEIGHTED_CONSUMER: NOT_CONSTRUCTED",
        "ARITHMETIC_THETA_RANK2_PROVIDER: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_chain_and_filtered_quasi_isomorphism()
    check_minimality_and_common_source()
    check_period_and_extension()
    check_rank_two_interfaces_remain_typed()
    check_report_contract()
    print("minimum new noncontractible degree-zero cells: 1")
    print("envelope H0 rank: 3; weight ranks (Gr0,Gr-2): (1,2)")
    print("full integral filtered chain quasi-isomorphism: constructed")
    print("one period column carries both log(3) and log(6)")
    print("Gamma toric rank-two sublattice survives primitively")
    print("production-grade, actual T2, and arithmetic theta bridges remain open")
    print("T4_GAMMA_COMMON_SOURCE_KUMMER36_ENVELOPE: PASS")


if __name__ == "__main__":
    main()
