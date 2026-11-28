#!/usr/bin/env python3
"""Absorb the T4/B=5 comparison shear into an actual defect direction."""

from __future__ import annotations

from functools import reduce
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t2_b5_minimal_rank2_chain_extension import primitive_bottom_row
from check_t2_fixed_b5_second_plucker_direction import (
    compound2,
    defect_pair,
    old_packet,
    primitive,
    weighted_gram,
    wedge4,
)
from t2_actual_central_transversality_open_point import compound_two, contraction_two
from t2_boundary_signed_cone import boundary_data
from t2_defect_quotient_minor import missing_coordinate_constraints


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-B5-SHEARED-EXTENSION-DIRECTION-ABSORPTION-AUDIT.md"
Q_CLEAR = 11_439_000


def denominator(vector: sp.MatrixBase) -> int:
    return int(reduce(sp.ilcm, (sp.denom(value) for value in vector), 1))


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def actual_defect_data() -> dict[str, sp.Matrix | int]:
    p_raw = old_packet()
    p_prim, p_den, g5 = primitive(p_raw)
    assert p_den == 1

    constraints, outgoing = missing_coordinate_constraints(5)
    kernel = sp.Matrix.hstack(*constraints.nullspace())
    pivots = list(constraints.rref()[1])
    small_inverse = constraints[:, pivots].inv()
    right_inverse = sp.zeros(10, 2)
    for local_row, ambient_row in enumerate(pivots):
        right_inverse[ambient_row, :] = small_inverse[local_row, :]

    sigma_raw = wedge4(right_inverse.row_join(kernel[:, :2]))
    defect = compound_two(outgoing) * contraction_two(constraints)
    q_raw = defect * sigma_raw
    q_prim, q_den, q_content = primitive(q_raw)
    assert q_den == Q_CLEAR and q_content == 1

    tau0 = wedge4(boundary_data(5)["pre_defect"])
    tau0_image = defect * tau0
    witness = next(i for i in range(p_raw.rows) if p_raw[i])
    inverse_scale = sp.cancel(p_raw[witness] / tau0_image[witness])
    assert sp.denom(inverse_scale) == 1
    assert defect * (inverse_scale * tau0) == p_raw

    tau_raw = inverse_scale * tau0
    tau_prim = tau_raw / g5
    sigma_q = Q_CLEAR * sigma_raw
    sigma_tilde = sigma_q - tau_prim
    q_tilde = q_prim - p_prim

    assert defect * tau_prim == p_prim
    assert defect * sigma_q == q_prim
    assert defect * sigma_tilde == q_tilde
    assert denominator(tau_raw) == 1
    assert denominator(tau_prim) == 8
    assert denominator(sigma_q) == 49_298
    assert denominator(sigma_tilde) == 197_192
    assert sp.ilcm(8, 49_298) == 197_192
    assert 197_192 // 49_298 == 4

    # Raw-scale alternatives, included to prevent silent basis conflation.
    assert defect * (Q_CLEAR * (sigma_raw - tau_raw)) == q_prim - Q_CLEAR * p_raw
    assert denominator(Q_CLEAR * (sigma_raw - tau_raw)) == 49_298
    assert defect * (sigma_q - tau_raw) == q_prim - p_raw
    assert denominator(sigma_q - tau_raw) == 49_298

    return {
        "defect": defect,
        "p_raw": p_raw,
        "p_prim": p_prim,
        "q_prim": q_prim,
        "tau_prim": tau_prim,
        "sigma_tilde": sigma_tilde,
        "g5": int(g5),
        "inverse_scale": int(inverse_scale),
    }


def literal_return() -> sp.Matrix:
    beta, _, _ = primitive_bottom_row()
    # The second target row is transported from the old basis by the same
    # shear; reconstruct the old sharp row by Bezout first.
    old_first = beta * defect_pair(old_packet())[0]
    x, y, divisor = map(
        int, sp.gcdex(int(old_first[0, 0]), int(old_first[0, 1]))
    )
    assert divisor == 72
    old_second = sp.Matrix([[-y, x]])
    shear = sp.Matrix([[1, -1], [0, 1]])
    return sp.Matrix.vstack(old_first, old_second) * shear


def check_target_metric_and_return(data: dict[str, sp.Matrix | int]) -> None:
    p_prim = data["p_prim"]
    q_prim = data["q_prim"]
    assert isinstance(p_prim, sp.MatrixBase) and isinstance(q_prim, sp.MatrixBase)
    old_target = sp.Matrix.hstack(p_prim, q_prim)
    shear = sp.Matrix([[1, -1], [0, 1]])
    target = old_target * shear
    assert target == sp.Matrix.hstack(p_prim, q_prim - p_prim)
    assert smith_factors(old_target) == smith_factors(target) == (1, 1)

    old_weighted = weighted_gram(old_target)
    predicted_weighted = shear.T * old_weighted * shear

    # Directly rebuild the weighted columns, rather than relying only on
    # congruence invariance.
    from t2_grassmann_graph_state import kernel_basis
    from t2_invariant_quotient_section import construct_section
    from t2_kernel_invariant_flag import constant_flag_basis
    from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers

    variable, _, _, section, _, _ = construct_section()
    target_frame = section.subs(variable, 4).row_join(
        kernel_basis() * constant_flag_basis()
    )
    coordinate_map = target_frame.inv(method="DM") * diagonal_powers(
        sp.Integer(3), UPPER_COL_J
    )
    direct_columns = compound2(coordinate_map) * target
    direct_weighted = (direct_columns.T * direct_columns).applyfunc(sp.cancel)
    assert direct_weighted == predicted_weighted
    assert direct_weighted[0, 0] > 0
    assert direct_weighted.det() == old_weighted.det() > 0

    beta, _, _ = primitive_bottom_row()
    returned = literal_return()
    assert returned[0, :] == beta * target
    assert returned.det() == 72
    assert smith_factors(returned) == (1, 72)

    node = sp.Matrix([[1, 3], [1, 6]])
    comparison = returned * node.inv()
    assert all(sp.denom(value) == 1 for value in comparison)
    assert returned == comparison * node
    assert smith_factors(comparison) == (1, 24)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "SHEARED_FULL_DEFECT_PREIMAGE: CONSTRUCTED",
        "SHEARED_TARGET_PAIR_SMITH: (1,1)",
        "SHEARED_STANDARD_SOURCE_DENOMINATOR: 197192",
        "INCREMENTAL_DENOMINATOR_OVER_SIGMA: 4",
        "SHEARED_ACTUAL_WEIGHTED_GRAM: POSITIVE_DEFINITE",
        "SHEARED_LITERAL_BETA5_RETURN: PRESERVED",
        "SHEARED_LITERAL_RETURN_SMITH: (1,72)",
        "SHEARED_T4_RELATIVE_COMPARISON_SMITH: (1,24)",
        "E0_TO_TAU5_PRIM_E1_TO_SIGMA_TILDE_DICTIONARY: CONSTRUCTED",
        "FIXED_PACKET_LABEL_PRESERVING_CHAIN_DIAGRAM: CONSTRUCTED",
        "OLD_CAP_CONTAINS_SIGMA_TILDE_INTEGRALLY: FALSE",
        "GLOBAL_STABILIZED_T4_T2_CHAIN: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    data = actual_defect_data()
    assert data["g5"] == 2450378146600784085576833106186448422904424
    check_target_metric_and_return(data)
    check_report_contract()
    print("raw p5 versus primitive p5 scale: separated")
    print("D5(sigma_q - tau_prim) = q_* - p5_prim")
    print("source denominators: tau_prim=8, sigma_q=49298, sheared=197192")
    print("sheared target Smith=(1,1), actual weighted Gram positive")
    print("literal beta5 return Smith=(1,72) preserved")
    print("rewritten fixed-packet label diagram: constructed")
    print("T4_B5_SHEARED_EXTENSION_DIRECTION_ABSORPTION: PASS")


if __name__ == "__main__":
    main()
