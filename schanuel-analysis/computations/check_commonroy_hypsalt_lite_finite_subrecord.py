#!/usr/bin/env python3
from dataclasses import dataclass
from pathlib import Path

import sympy as sp

from check_commonroy_q2_changed_owner_integral_square import induced_lowering
from check_commonroy_q2_quotient_stabilization import (
    flint_matrix,
    integral_kernel,
    smith_factors,
)
from check_commonroy_q2_typed_mixed_corner_closure import build_corner


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-HYPSALT-LITE-FINITE-SUBRECORD-ASSEMBLY.md"


def integer_matrix(matrix):
    return sp.Matrix(matrix.nrows(), matrix.ncols(), lambda i, j: int(matrix[i, j]))


def denominator_lcm(matrix):
    value = 1
    for entry in matrix:
        value = int(sp.ilcm(value, int(sp.denom(entry))))
    return value


@dataclass(frozen=True)
class FiniteCommonRoyHypsAltLite:
    source_lowering: sp.Matrix
    false_kernel: sp.Matrix
    quotient_map: sp.Matrix
    endpoint_path: sp.Matrix
    active_metric: sp.Matrix
    descended_lowering: sp.Matrix
    comparison_glue: sp.Matrix
    comparison_metric: sp.Matrix
    direct_gram: sp.Matrix
    finite_group_order: int
    active_character_count: int
    completed_character_count: int
    annihilator_order: int


def build_record() -> FiniteCommonRoyHypsAltLite:
    maps, lowering, _, _, corners, _, _ = build_corner()
    f0 = maps[0].col_join(corners[0])
    f1 = maps[1].col_join(corners[1])
    endpoint_path = f1.col_join(sp.eye(12)[[0, 4, 8], :])
    retained = [row for row in range(f0.rows) if row not in (16, 17, 18)]
    correction = f0[retained, :]

    hnf_raw, transform_raw = flint_matrix(correction).hnf(transform=True)
    hnf = integer_matrix(hnf_raw)
    transform = integer_matrix(transform_raw)
    nonzero = [
        row for row in range(hnf.rows)
        if any(hnf[row, column] for column in range(hnf.cols))
    ]
    quotient_map = hnf[nonzero, :]
    coefficient = transform.inv()[:, nonzero]
    active_metric = coefficient.T * coefficient
    false_kernel = integral_kernel(correction)

    pivots = list(quotient_map.rref()[1])
    descended = (
        (quotient_map * lowering)[:, pivots]
        * quotient_map[:, pivots].inv()
    )
    glue = endpoint_path.col_join(quotient_map)
    metric = sp.diag(sp.eye(24), active_metric)
    direct_gram = f0.T * f0 + f1.T * f1

    return FiniteCommonRoyHypsAltLite(
        source_lowering=lowering,
        false_kernel=false_kernel,
        quotient_map=quotient_map,
        endpoint_path=endpoint_path,
        active_metric=active_metric,
        descended_lowering=descended,
        comparison_glue=glue,
        comparison_metric=metric,
        direct_gram=direct_gram,
        finite_group_order=8**5,
        active_character_count=10,
        completed_character_count=2**10,
        annihilator_order=2**5,
    )


def main() -> None:
    record = build_record()
    R = record.quotient_map
    K = record.false_kernel
    A = record.endpoint_path
    M = record.active_metric
    S = record.descended_lowering
    T = record.source_lowering
    G = record.comparison_glue
    H = record.comparison_metric

    expected_kernel = sp.zeros(12, 2)
    expected_kernel[0, 0] = expected_kernel[9, 0] = 1
    expected_kernel[1, 1] = expected_kernel[10, 1] = 1
    assert K == expected_kernel
    assert R.shape == (10, 12) and R.rank() == 10
    assert smith_factors(R) == (1,) * 10
    assert R * K == sp.zeros(10, 2)
    assert (A * K).rank() == 2
    assert G.rank() == 12

    assert M.shape == (10, 10) and M.det() == 1900
    assert smith_factors(M) == (1,) * 8 + (10, 190)
    assert G.T * H * G == record.direct_gram
    assert S * R == R * T
    assert S**2 == sp.zeros(10)
    assert smith_factors(S) == (2, 4)

    adjoint = record.direct_gram.inv() * G.T * H
    projection = G * adjoint
    assert projection**2 == projection
    assert projection.rank() == 12
    assert denominator_lcm(projection[:24, 24:]) == 2288515494
    compressed = G * T * adjoint
    assert compressed * G == G * T
    assert projection * compressed == compressed * projection == compressed
    assert denominator_lcm(compressed) == 381419249

    assert record.finite_group_order == 32768
    assert record.active_character_count == 10
    assert record.completed_character_count == 1024
    assert record.annihilator_order == 32
    assert record.finite_group_order // record.completed_character_count == 32

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "FINITE SINGLE-OBJECT RECORD                           ASSEMBLED",
        "FINITE MAP/LATTICE/METRIC IDENTITIES                  CLOSED EXACTLY",
        "FINITE TEST KERNEL                                    rank 2 EXACT",
        "L1  labelled Kummer/logarithm attachment",
        "FINITE COMMON-WITNESS CORE                            CLOSED",
        "COMMONROYHYPSALTLITE / GATE I / SCHANUEL              OPEN",
    ):
        assert token in text, token

    print("COMMONROY_HYPSALT_LITE_FINITE_SUBRECORD: PASS")
    print("FINITE_COMMON_WITNESS_CORE: CLOSED")
    print("GLOBAL_FIELDS_L1_TO_L4: OPEN")


if __name__ == "__main__":
    main()
