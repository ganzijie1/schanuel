"""Exact owner checks for attaching finite edges to actual Roy records."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_commonroy_hypsalt_lite_finite_subrecord import build_record
from check_rembt_diagonal_positive_pair_terminal_map import (
    check_adjacent_active_candidate,
)
from check_selected_roy_afrec_t4_same_object_bridge_audit import (
    check_afrec_chart_packet,
)
from common_roy_certificate_prototype import relation_free_system


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ACTUAL-ROY-EDGE-SAME-OBJECT-ATTACHMENT-AUDIT.md"


def smith_factors(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[index, index]))
        for index in range(min(normal.rows, normal.cols))
        if normal[index, index]
    )


def valuation(value: int, prime: int) -> int:
    exponent = 0
    while value and value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def check_commonroy_exponent_obstruction() -> None:
    record = build_record()
    assert record.finite_group_order == 8**5

    local_group = [
        (left, right)
        for left in range(4)
        for right in range(4)
        if (left - right) % 2 == 0
    ]
    orders = []
    for element in local_group:
        current = (0, 0)
        for order in range(1, 5):
            current = (
                (current[0] + element[0]) % 4,
                (current[1] + element[1]) % 4,
            )
            if current == (0, 0):
                orders.append(order)
                break
    assert sorted(orders) == [1, 2, 2, 2, 4, 4, 4, 4]
    assert max(orders) == 4 < 16
    assert record.quotient_map.shape == (10, 12)
    assert record.quotient_map.rank() == 10


def crc_reduced_matrix() -> sp.Matrix:
    phi_free, ambient_basis, _ = relation_free_system()
    quotient_degrees = sorted({a + 2 * b for a, b in ambient_basis})
    rho = sp.zeros(len(quotient_degrees), len(ambient_basis))
    for column, (a, b) in enumerate(ambient_basis):
        rho[quotient_degrees.index(a + 2 * b), column] = 1
    return rho * phi_free


def check_crc_and_production_exponents() -> None:
    phi = crc_reduced_matrix()
    factors = smith_factors(phi)
    assert phi.shape == (7, 8)
    assert factors == (1, 1, 1, 1, 2, 6, 132)
    two_primary = tuple(valuation(value, 2) for value in factors if value % 2 == 0)
    assert two_primary == (1, 1, 2)
    assert max(two_primary) == 2

    # Coordinate-prime specialization P_* from the production endpoint audit.
    production = sp.Matrix(
        [
            [7, 0, 5, 0, 13, 0, 8, 0],
            [0, 0, 0, 0, -4, 0, 12, 0],
            [0, 0, 0, 0, 9, 0, 6, 0],
        ]
    )
    assert smith_factors(production) == (1, 1, 132)
    assert valuation(132, 2) == 2


def check_afrec_type_obstruction() -> None:
    chart_rank, chart_degree = check_afrec_chart_packet()
    assert (chart_rank, chart_degree) == (18, 4)


def check_declared_missing_owner_fields() -> None:
    contracts = {
        "SELECTED-ROY-AFREC-T4-SAME-OBJECT-BRIDGE-AUDIT.md": (
            "pre-exterior source map alpha_N                              OPEN",
            "saturated target/H0 map beta_N                               OPEN",
        ),
        "COMMONROY-HYPSALT-LITE-FINITE-SUBRECORD-ASSEMBLY.md": (
            "LABELLED KUMMER RETURN                                OPEN",
            "SAME-OBJECT HEIGHT/COVOLUME                           OPEN",
        ),
        "CRC-WMTT-SAME-OBJECT-CERTIFICATE-AUDIT.md": (
            "ACTUAL_T2_GLOBAL_METRIC=OPEN",
            "ROY_SMALLNESS_ON_SAME_CERTIFICATE=OPEN",
        ),
        "ROY-COEFFICIENT-FUNCTORIAL-PRODUCTION-ENDPOINT.md": (
            "ARBITRARY-PRIME SATURATED TENSOR T_N                    OPEN",
            "PRODUCTION LOWERING-STABLE COMPLEMENT                   OPEN",
        ),
    }
    for filename, markers in contracts.items():
        text = (ROOT / filename).read_text(encoding="utf-8")
        for marker in markers:
            assert marker in text


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "COMMONROY_ENDPOINT_CAN_OWN_Z16_MARK: FALSE",
        "CRC_WMTT_COKERNEL_CAN_OWN_Z16_MARK: FALSE",
        "COORDINATE_PRODUCTION_COKERNEL_CAN_OWN_Z16_MARK: FALSE",
        "HNF_TO_ACTUAL_ROY_LABELLED_ALPHA_MAP: NOT_EMITTED",
        "ACTUAL_TWO_VARIABLE_ROY_EVALUATION_COMMUTING_SQUARE: NOT_CONSTRUCTED",
        "FAILURE_REASON_IS_ONLY_DIMENSION_OR_SMITH_MISMATCH: FALSE",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    # Recompute the actual Z/16 derivative isomorphism first; discard its
    # exact HNF objects before constructing the smaller Roy records.
    check_adjacent_active_candidate()
    check_commonroy_exponent_obstruction()
    check_crc_and_production_exponents()
    check_afrec_type_obstruction()
    check_declared_missing_owner_fields()
    check_report_contract()
    print("T4_ACTUAL_ROY_EDGE_SAME_OBJECT_ATTACHMENT=PASS")
    print("DERIVATIVE_Z16_TO_EXISTING_FINITE_ROY_ENDPOINT=IMPOSSIBLE_STRICTLY")
    print("HNF_ORDER2_TO_ACTUAL_ROY_LABELLED_SQUARE=NOT_EMITTED")
    print("ACTUAL_TWO_VARIABLE_ROY_COMMUTING_SQUARE=NOT_CONSTRUCTED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
