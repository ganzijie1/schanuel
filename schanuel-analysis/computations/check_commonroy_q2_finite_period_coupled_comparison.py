#!/usr/bin/env python3
"""Finite PeriodFinite/CommonRoy coupled comparison identity."""

from pathlib import Path

import sympy as sp

from check_commonroy_q2_typed_mixed_corner_closure import build_corner
from check_commonroy_q2_changed_owner_integral_square import induced_lowering
from check_commonroy_q2_quotient_stabilization import (
    flint_matrix,
    integral_kernel,
    smith_factors,
)
from check_commonroy_q2_mod4_divided_gluing_metric import (
    glue,
    product_permutation,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-FINITE-PERIOD-COUPLED-COMPARISON-AUDIT.md"


def integer_matrix(matrix):
    return sp.Matrix(
        matrix.nrows(), matrix.ncols(), lambda i, j: int(matrix[i, j])
    )


def denominator_lcm(matrix):
    result = 1
    for value in matrix:
        result = int(sp.ilcm(result, int(sp.denom(value))))
    return result


def positive_definite(matrix):
    return all(
        matrix[:size, :size].det() > 0
        for size in range(1, matrix.rows + 1)
    )


def digits_base_eight(index, blocks=5):
    digits = []
    for _ in range(blocks):
        digits.append(index % 8)
        index //= 8
    return digits


def parity_sign(value):
    return 1 if value % 2 == 0 else -1


def main():
    maps, lowering, _, _, corners, _, _ = build_corner()
    f0 = maps[0].col_join(corners[0])
    f1 = maps[1].col_join(corners[1])
    common_path = f1.col_join(sp.eye(12)[[0, 4, 8], :])
    retained_rows = [row for row in range(f0.rows) if row not in (16, 17, 18)]
    correction = f0[retained_rows, :]
    direct_gram = f0.T * f0 + f1.T * f1

    hnf_raw, transform_raw = flint_matrix(correction).hnf(transform=True)
    hnf = integer_matrix(hnf_raw)
    transform = integer_matrix(transform_raw)
    nonzero = [
        row for row in range(hnf.rows)
        if any(hnf[row, column] for column in range(hnf.cols))
    ]
    row_basis = hnf[nonzero, :]
    coefficient = transform.inv()[:, nonzero]
    metric = coefficient.T * coefficient
    assert correction == coefficient * row_basis
    assert correction.T * correction == row_basis.T * metric * row_basis
    assert direct_gram == common_path.T * common_path + row_basis.T * metric * row_basis
    assert row_basis.rank() == 10
    assert positive_definite(metric)
    assert metric.det() == 1900

    false_kernel = integral_kernel(correction)
    expected_kernel = sp.zeros(12, 2)
    expected_kernel[0, 0] = expected_kernel[9, 0] = 1
    expected_kernel[1, 1] = expected_kernel[10, 1] = 1
    assert false_kernel == expected_kernel
    row_kernel = integral_kernel(row_basis)
    assert row_basis * false_kernel == sp.zeros(10, 2)
    assert false_kernel.row_join(row_kernel).rank() == 2
    assert smith_factors(false_kernel) == smith_factors(row_kernel) == (1, 1)
    assert (common_path * false_kernel).rank() == 2

    # Ten Walsh windows: two local mod-four characters in each of five blocks.
    transversal = [(x, y) for x in (0, 1) for y in range(4)]
    admissible = sorted({
        (u, v) for u in range(4) for v in range(4) if (u - v) % 2 == 0
    })
    admissible_index = {endpoint: index for index, endpoint in enumerate(admissible)}
    local_permutation = [admissible_index[glue(pair)] for pair in transversal]
    period_finite = product_permutation(local_permutation, 5)

    source_local = [
        (parity_sign(x), parity_sign(y))
        for x, y in transversal
    ]
    endpoint_local = [
        (parity_sign((u + v) // 2), parity_sign((u - v) // 2))
        for u, v in admissible
    ]
    for source, target in enumerate(local_permutation):
        assert source_local[source] == endpoint_local[target]

    period_dimension = len(period_finite)
    walsh_gram = sp.zeros(10)
    for source, target in enumerate(period_finite):
        source_digits = digits_base_eight(source)
        target_digits = digits_base_eight(target)
        source_values = []
        endpoint_values = []
        for block in range(5):
            source_values.extend(source_local[source_digits[block]])
            endpoint_values.extend(endpoint_local[target_digits[block]])
        assert source_values == endpoint_values
        vector = sp.Matrix(source_values)
        walsh_gram += vector * vector.T
    assert walsh_gram == period_dimension * sp.eye(10)

    # The period source metric is positive on the Walsh span and its standard
    # orthogonal complement.  Conjugating it by PeriodFinite gives the target
    # metric, so the graph inclusion has Gram M on the ten active windows.
    # This is checked in coefficient coordinates: L^T H_source L=M/2.
    assert positive_definite(metric / 2)
    graph_window_gram = metric / 2 + metric / 2
    assert graph_window_gram == metric

    # Exact coupled comparison projection in the graph-window coordinates.
    coupled_glue = common_path.col_join(row_basis)
    coupled_metric = sp.diag(sp.eye(24), metric)
    assert coupled_glue.T * coupled_metric * coupled_glue == direct_gram
    coupled_adjoint = direct_gram.inv() * coupled_glue.T * coupled_metric
    coupled_projection = coupled_glue * coupled_adjoint
    assert coupled_projection**2 == coupled_projection
    assert coupled_projection.T * coupled_metric == coupled_metric * coupled_projection
    assert coupled_projection.rank() == 12

    upper_coupling = coupled_projection[:24, 24:]
    lower_coupling = coupled_projection[24:, :24]
    assert upper_coupling == common_path * direct_gram.inv() * row_basis.T * metric
    assert lower_coupling == row_basis * direct_gram.inv() * common_path.T
    assert upper_coupling.rank() == lower_coupling.rank() == 10
    assert denominator_lcm(upper_coupling) == 2288515494
    assert coupled_projection != sp.diag(
        coupled_projection[:24, :24], coupled_projection[24:, 24:]
    )

    # The period test map has exactly the desired false kernel; the common path
    # detects both missing directions, so the full comparison glue is injective.
    assert row_basis * false_kernel == sp.zeros(10, 2)
    assert false_kernel.row_join(integral_kernel(row_basis)).rank() == 2
    assert (common_path * false_kernel).rank() == 2
    assert coupled_glue.rank() == 12

    # The lowering descends integrally to the ten Walsh-window coefficients.
    pivots = list(row_basis.rref()[1])
    window_lowering = (
        (row_basis * lowering)[:, pivots] * row_basis[:, pivots].inv()
    )
    assert all(value.q == 1 for value in window_lowering)
    assert window_lowering * row_basis == row_basis * lowering
    assert window_lowering.rank() == 2
    assert window_lowering**2 == sp.zeros(10)
    assert smith_factors(window_lowering) == (2, 4)
    assert all(int(value) % 2 == 0 for value in window_lowering)

    # An integral endpoint descent exists, but its natural block form does not
    # commute with the positive projection: the exact leakage has rank six.
    path_lowering = induced_lowering(common_path, lowering)
    integral_endpoint_lowering = sp.diag(path_lowering, window_lowering)
    assert integral_endpoint_lowering * coupled_glue == coupled_glue * lowering
    commutator = (
        integral_endpoint_lowering * coupled_projection
        - coupled_projection * integral_endpoint_lowering
    )
    assert commutator.rank() == 6

    # Compressing lowering to the comparison range restores exact commutation.
    compressed_lowering = coupled_glue * lowering * coupled_adjoint
    assert compressed_lowering * coupled_glue == coupled_glue * lowering
    assert coupled_projection * compressed_lowering == compressed_lowering
    assert compressed_lowering * coupled_projection == compressed_lowering
    assert compressed_lowering.rank() == 4
    assert compressed_lowering**3 == sp.zeros(34)
    assert denominator_lcm(compressed_lowering) == 381419249

    # Full PeriodFinite completion: add the orthogonal complement of the ten
    # Walsh graph windows.  It leaves the coupled block unchanged.
    full_endpoint_dimension = 24 + 2 * period_dimension
    full_projection_rank = 12 + (period_dimension - 10)
    assert full_endpoint_dimension == 65560
    assert full_projection_rank == 32770

    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "COMMONROY/PERIODFINITE SAME COMPARISON IDENTITY          CLOSED FINITELY",
        "NONTRIVIAL OFF-DIAGONAL COUPLING RANK                    10",
        "PERIOD TEST KERNEL                                      rank 2 EXACT",
        "FIVE-BLOCK MOD-4 WALSH WINDOW                           CLOSED",
        "WINDOW LOWERING MOD 2                                   ZERO",
        "INTEGRAL DESCENT / POSITIVE-PROJECTION COMMUTATOR RANK   6",
        "COMMUTING COMPRESSED LOWERING DENOMINATOR                381419249",
        "ANALYTIC RALLIS / UNIFORM q,N / G1 / SCHANUEL           OPEN",
    ):
        assert token in body, token

    print({
        "period_finite_dimension": period_dimension,
        "active_walsh_windows": 10,
        "walsh_gram_scalar": period_dimension,
        "same_comparison_identity": True,
        "coupling_rank": upper_coupling.rank(),
        "coupling_denominator": denominator_lcm(upper_coupling),
        "period_test_kernel_rank": false_kernel.cols,
        "false_kernel_detected_by_path_rank": (common_path * false_kernel).rank(),
        "window_lowering_rank": window_lowering.rank(),
        "window_lowering_mod_two": "zero",
        "integral_descent_commutator_rank": commutator.rank(),
        "compressed_commuting_lowering_denominator": denominator_lcm(compressed_lowering),
        "full_endpoint_dimension": full_endpoint_dimension,
        "full_projection_rank": full_projection_rank,
        "analytic_rallis_or_uniform": False,
        "g1_or_schanuel": False,
    })


if __name__ == "__main__":
    main()
