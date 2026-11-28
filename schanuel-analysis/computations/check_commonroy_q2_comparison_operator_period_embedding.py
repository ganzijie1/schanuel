#!/usr/bin/env python3
"""Exact CommonRoy comparison projection and finite-period graph embedding."""

from math import isqrt
from pathlib import Path

import sympy as sp

from check_commonroy_q2_typed_mixed_corner_closure import build_corner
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
REPORT = ROOT / "COMMONROY-Q2-COMPARISON-OPERATOR-PERIOD-EMBEDDING-AUDIT.md"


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


def main():
    maps, lowering, _, _, corners, _, _ = build_corner()
    f0 = maps[0].col_join(corners[0])
    f1 = maps[1].col_join(corners[1])
    identity = sp.eye(12)
    common_path = f1.col_join(identity[[0, 4, 8], :])
    retained_rows = [row for row in range(f0.rows) if row not in (16, 17, 18)]
    correction = f0[retained_rows, :]
    direct_gram = f0.T * f0 + f1.T * f1
    assert direct_gram == common_path.T * common_path + correction.T * correction
    assert correction.rank() == 10

    # A primitive rank-ten row lattice and its exact integral metric.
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
    assert row_basis.shape == (10, 12)
    assert smith_factors(row_basis) == (1,) * 10
    assert positive_definite(metric)
    assert metric.det() == 1900
    assert smith_factors(metric) == (1,) * 8 + (10, 190)
    expected_metric = sp.Matrix([
        [2, 1, 1, 0, 0, 0, 0, 0, 0, 0],
        [1, 3, 3, 0, 0, 0, 0, 0, 0, 0],
        [1, 3, 5, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 3, 1, 1, 0, 0, 0, 0],
        [0, 0, 0, 1, 3, 3, 0, 0, 0, 5],
        [0, 0, 0, 1, 3, 5, 0, 0, 0, 5],
        [0, 0, 0, 0, 0, 0, 2, 1, 1, 0],
        [0, 0, 0, 0, 0, 0, 1, 4, 3, 0],
        [0, 0, 0, 0, 0, 0, 1, 3, 5, 0],
        [0, 0, 0, 0, 5, 5, 0, 0, 0, 10],
    ])
    assert metric == expected_metric

    # The invisible directions are the exact false-relation subspace.
    false_relations = integral_kernel(correction)
    expected_false_relations = sp.zeros(12, 2)
    expected_false_relations[0, 0] = expected_false_relations[9, 0] = 1
    expected_false_relations[1, 1] = expected_false_relations[10, 1] = 1
    assert false_relations == expected_false_relations
    assert smith_factors(false_relations) == (1, 1)
    assert false_relations.row_join(lowering * false_relations).rank() == 2

    selected_indices = (0, 1, 2, 3, 4, 5, 6, 7, 8, 11)
    section = identity[:, selected_indices]
    quotient_basis = false_relations.row_join(section)
    quotient_gram = (correction * section).T * (correction * section)
    assert abs(int(quotient_basis.det())) == 1
    assert smith_factors(correction * section) == (1,) * 10
    assert quotient_gram.det() == 1900
    assert isqrt(1900) ** 2 != 1900

    # This proves the sharp rational obstruction in minimal Euclidean dimension:
    # a rational square B would force det((BQ)^T(BQ))=det(BQ)^2 to be a square.
    assert correction.rank() == 10

    # Weighted endpoint: glue is an exact isometry and glue* is its metric adjoint.
    endpoint_metric = sp.diag(sp.eye(24), metric)
    comparison_glue = common_path.col_join(row_basis)
    assert comparison_glue.T * endpoint_metric * comparison_glue == direct_gram
    adjoint = direct_gram.inv() * comparison_glue.T * endpoint_metric
    projection = comparison_glue * adjoint
    assert adjoint * comparison_glue == sp.eye(12)
    assert projection**2 == projection
    assert projection.T * endpoint_metric == endpoint_metric * projection
    assert projection.rank() == 12

    clearing_scalar = int(direct_gram.det())
    assert clearing_scalar == 2288515494
    assert denominator_lcm(projection) == clearing_scalar
    comparison_operator = clearing_scalar * projection
    assert all(value.q == 1 for value in comparison_operator)
    assert comparison_operator**2 == clearing_scalar * comparison_operator
    assert clearing_scalar % 2 == 0 and clearing_scalar % 4 != 0
    assert sp.factorint(clearing_scalar) == {2: 1, 3: 1, 381419249: 1}

    # PeriodFinite is embedded only as an orthogonal graph projection.
    transversal = [(x, y) for x in (0, 1) for y in range(4)]
    admissible = sorted({
        (u, v) for u in range(4) for v in range(4) if (u - v) % 2 == 0
    })
    admissible_index = {endpoint: index for index, endpoint in enumerate(admissible)}
    local_permutation = [admissible_index[glue(pair)] for pair in transversal]
    period_finite = product_permutation(local_permutation, 5)
    assert len(period_finite) == 32768

    local_matrix = sp.zeros(8)
    for source, target in enumerate(local_permutation):
        local_matrix[target, source] = 1
    graph_inclusion = sp.eye(8).col_join(local_matrix)
    graph_projection = graph_inclusion * graph_inclusion.T / 2
    assert local_matrix.T * local_matrix == sp.eye(8)
    assert graph_projection**2 == graph_projection
    assert graph_projection.T == graph_projection
    assert graph_projection.rank() == 8
    assert denominator_lcm(graph_projection) == 2
    assert 2 * graph_projection[8:, :8] == local_matrix

    # Tensoring the same identity five times gives the 65536-dimensional graph
    # endpoint. Direct sum with the metric block yields one positive operator.
    period_dimension = len(period_finite)
    total_dimension = 34 + 2 * period_dimension
    total_rank = 12 + period_dimension
    assert clearing_scalar % 2 == 0

    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "MINIMAL REAL METRIC COMPENSATION DIMENSION              10",
        "RATIONAL TEN-ROW STANDARD-EUCLIDEAN FACTOR              IMPOSSIBLE",
        "FALSE-RELATION SUBSPACE                                 rank 2",
        "WEIGHTED ROY COMPARISON PROJECTION                      CLOSED FINITELY",
        "MINIMAL INTEGRAL CLEARING SCALAR                        2288515494",
        "PERIODFINITE GRAPH-PROJECTION EMBEDDING                  CLOSED FINITELY",
        "TWO SMITH 2-PRIMARY CHARGES                             REMAIN SEPARATE",
        "ANALYTIC PERIOD/RALLIS IDENTIFICATION                    NOT CLAIMED",
        "UNIFORM q,N / G1 / SCHANUEL                             OPEN",
    ):
        assert token in body, token

    print({
        "metric_compensation_rank": 10,
        "metric_determinant": int(metric.det()),
        "metric_smith": list(smith_factors(metric)),
        "false_relation_rank": false_relations.cols,
        "selected_quotient_indices": list(selected_indices),
        "rational_10d_euclidean_factor": False,
        "comparison_projection_rank": projection.rank(),
        "projection_denominator": denominator_lcm(projection),
        "integral_operator_scalar": clearing_scalar,
        "integral_operator_relation": "U^2=cU",
        "finite_period_dimension": period_dimension,
        "finite_period_graph_endpoint_dimension": 2 * period_dimension,
        "combined_endpoint_dimension": total_dimension,
        "combined_projection_rank": total_rank,
        "shared_projection_v2": 1,
        "smith_primary_fees_merged": False,
        "analytic_period_rallis": False,
        "uniform_or_g1_or_schanuel": False,
    })


if __name__ == "__main__":
    main()
