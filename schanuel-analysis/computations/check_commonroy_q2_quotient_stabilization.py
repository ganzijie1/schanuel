#!/usr/bin/env python3
"""Exact low-memory q=2 quotient/stabilization audit."""

from itertools import combinations
from pathlib import Path

from flint import fmpz_mat
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_commonroy_q2_rational_weighted_frame import lowering, packet


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-QUOTIENT-STABILIZATION-AUDIT.md"


def flint_matrix(matrix):
    return fmpz_mat(matrix.rows, matrix.cols, [int(value) for value in matrix])


def integral_kernel(matrix):
    hnf, transform = flint_matrix(matrix).transpose().hnf(transform=True)
    zero_rows = [
        row for row in range(hnf.nrows())
        if all(hnf[row, column] == 0 for column in range(hnf.ncols()))
    ]
    if not zero_rows:
        return sp.zeros(matrix.cols, 0)
    return sp.Matrix(
        matrix.cols,
        len(zero_rows),
        lambda row, column: int(transform[zero_rows[column], row]),
    )


def saturated_columns(matrix):
    return integral_kernel(integral_kernel(matrix.T).T)


def smith_factors(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[index, index]))
        for index in range(min(normal.shape))
        if normal[index, index]
    )


def full_lowering(columns, mode_columns):
    _, local = lowering()
    result = sp.zeros(18)
    for selected in mode_columns:
        for local_row, global_row in enumerate(selected):
            for local_column, global_column in enumerate(selected):
                result[global_row, global_column] = local[local_row, local_column]
    return result


def filtered_intersection(basis, columns, level):
    outside = [index for index, label in enumerate(columns) if label[0] > level]
    return basis * integral_kernel(basis[outside, :]) if outside else basis


def build_data():
    columns, phi, blocks, mode_columns = packet()
    t = full_lowering(columns, mode_columns)
    kernel = integral_kernel(phi)
    raw_closure = kernel.row_join(t * kernel).row_join(t**2 * kernel)
    closure = saturated_columns(raw_closure)

    w0 = filtered_intersection(closure, columns, 0)
    w1 = filtered_intersection(closure, columns, 1)
    # This fixed choice is a filtered unimodular complement of K in S.
    extra = w0.row_join(w1[:, [0, 7]])
    relation_basis = kernel.row_join(extra)
    pivots = list(relation_basis.T.rref()[1])
    relation_lowering = (
        relation_basis[pivots, :].inv() * (t * relation_basis)[pivots, :]
    )

    cross = sp.zeros(6, 18)
    for row, column, value in (
        (0, 7, -1), (1, 8, -2), (2, 10, -1),
        (3, 11, -2), (4, 16, -2), (5, 13, -2),
    ):
        cross[row, column] = value

    auxiliary_projection = sp.zeros(6, 10)
    auxiliary_projection[:, 4:] = sp.eye(6)
    stabilized_relation = relation_basis.col_join(auxiliary_projection)
    stabilized_phi = phi.row_join(-phi * extra)
    stabilized_lowering = (
        t.row_join(sp.zeros(18, 6)).col_join(cross.row_join(sp.zeros(6)))
    )
    return (
        columns, phi, mode_columns, t, kernel, raw_closure, closure,
        extra, relation_basis, relation_lowering, cross,
        stabilized_relation, stabilized_phi, stabilized_lowering,
    )


def check_naked_quotient(phi, mode_columns, t, kernel):
    assert phi.shape == (16, 18) and phi.rank() == 14
    assert smith_factors(phi) == (1,) * 13 + (2,)
    assert [row for row in range(16) if phi[row, :] == sp.zeros(1, 18)] == [12, 14]
    assert kernel.shape == (18, 4) and smith_factors(kernel) == (1,) * 4
    assert (phi * t * kernel).rank() == 4
    assert smith_factors(phi * t * kernel) == (1, 2, 2, 2)
    assert (phi * t**2 * kernel).rank() == 2
    assert t**3 == sp.zeros(18)
    invariant_constraints = (phi * t * kernel).col_join(phi * t**2 * kernel)
    assert invariant_constraints.rank() == 4

    for selected in mode_columns:
        projection = sp.zeros(18)
        for index in selected:
            projection[index, index] = 1
        assert (phi * projection * kernel).rank() == 4


def check_complements(phi, t, kernel):
    orthogonal = integral_kernel(kernel.T)
    projector = sp.eye(18) - kernel * (kernel.T * kernel).inv() * kernel.T
    assert (kernel.T * kernel).det() == 37392
    assert sp.ilcm(*[sp.denom(value) for value in projector]) == 37392
    assert smith_factors(kernel.row_join(orthogonal)) == (1,) * 17 + (37392,)
    assert (kernel.T * t * orthogonal).rank() == 3
    restricted = phi * orthogonal
    assert smith_factors(restricted) == (1,) * 12 + (2, 37392)
    assert (restricted.T * restricted).det() == 5592646656


def check_closure(columns, t, kernel, raw, closure):
    assert kernel.row_join(t * kernel).rank() == 8
    assert raw.rank() == closure.rank() == 10
    pivots = list(closure.T.rref()[1])
    inclusion = closure[pivots, :].inv() * raw[pivots, :]
    assert all(value.q == 1 for value in inclusion)
    assert smith_factors(inclusion) == (1,) * 5 + (2, 2, 2, 16, 16)
    assert closure.row_join(t * closure).rank() == 10

    filtered = []
    for level in range(3):
        filtered.append((
            filtered_intersection(kernel, columns, level).rank(),
            filtered_intersection(closure, columns, level).rank(),
        ))
    assert filtered == [(0, 4), (2, 8), (4, 10)]


def quotient_complement(kernel):
    # Only 3060 candidates; the first displayed unit completion is stable.
    selected = (0, 1, 2, 3, 4, 6, 7, 8, 12, 13, 14, 15, 16, 17)
    complement = sp.eye(18)[:, selected]
    assert kernel.row_join(complement).det() == 1
    return complement


def check_stabilization(
    columns, phi, t, kernel, closure, extra, relation_basis,
    relation_lowering, cross, stabilized_relation, stabilized_phi,
    stabilized_lowering,
):
    assert relation_basis.rank() == 10
    assert relation_basis.row_join(closure).rank() == 10
    assert t * relation_basis == relation_basis * relation_lowering
    assert cross * relation_basis == relation_lowering[4:, :]
    assert max(abs(value) for value in cross) == 2

    auxiliary_levels = (0, 0, 0, 0, 1, 1)
    for row, level in enumerate(auxiliary_levels):
        for column, label in enumerate(columns):
            if cross[row, column]:
                assert level <= label[0] - 1

    assert stabilized_phi * stabilized_relation == sp.zeros(16, 10)
    assert stabilized_phi.rank() == 14
    assert stabilized_relation.rank() == 10
    assert stabilized_lowering * stabilized_relation == (
        stabilized_relation * relation_lowering
    )
    assert stabilized_lowering**3 == sp.zeros(24)
    assert smith_factors(stabilized_relation) == (1,) * 10
    assert smith_factors(stabilized_phi) == (1,) * 13 + (2,)

    original_complement = quotient_complement(kernel)
    complement = original_complement.col_join(sp.zeros(6, 14))
    based_change = stabilized_relation.row_join(complement)
    assert based_change.det() == 1
    quotient_map = stabilized_phi * complement
    assert smith_factors(quotient_map) == (1,) * 13 + (2,)
    gram = quotient_map.T * quotient_map
    assert gram.det() == 4
    gram8 = sp.Matrix([
        [2, 1, 1, 3, 2, 0, 0, 0], [1, 3, 3, 2, 5, 0, 0, 0],
        [1, 3, 5, 2, 6, 0, 0, 0], [3, 2, 2, 10, 8, 0, 3, 4],
        [2, 5, 6, 8, 13, 0, 2, 4], [0, 0, 0, 0, 0, 2, 1, 1],
        [0, 0, 0, 3, 2, 1, 3, 3], [0, 0, 0, 4, 4, 1, 3, 5],
    ])
    gram6 = sp.Matrix([
        [2, 1, 1, 3, 2, 2], [1, 3, 3, 2, 5, 6],
        [1, 3, 5, 2, 6, 10], [3, 2, 2, 10, 8, 8],
        [2, 5, 6, 8, 13, 16], [2, 6, 10, 8, 16, 24],
    ])
    assert gram == sp.diag(gram8, gram6)

    based_lowering = based_change.inv() * stabilized_lowering * based_change
    assert based_lowering[10:, :10] == sp.zeros(14, 10)
    quotient_lowering = based_lowering[10:, 10:]
    assert all(value.q == 1 for value in quotient_lowering)
    assert quotient_lowering**3 == sp.zeros(14)

    # Triangular graph minimality: projection is a T-stable owner containing K.
    assert closure.rank() - kernel.rank() == 6
    assert [
        filtered_intersection(closure, columns, level).rank()
        - filtered_intersection(kernel, columns, level).rank()
        for level in range(3)
    ] == [4, 6, 6]


def check_report():
    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "NAKED QUOTIENT LOWERING                                   NOT DEFINED",
        "NAKED QUOTIENT INDIVIDUAL MODE MAPS                       NOT DEFINED",
        "RATIONAL ORTHOGONAL COMPLEMENT OWNER SPLITTING            FALSE",
        "MINIMAL TRIANGULAR GRAPH STABILIZATION DIMENSION           6",
        "q=2 INTEGRAL OWNER-RETAINING STABILIZED ENDPOINT           FINITE WITNESS",
        "STABILIZED SAME-OBJECT WEIGHTED MODE FRAME                 OPEN",
        "UNIFORM RationalWeightedRoyFrame / G1 / CRC-1 / SCHANUEL  OPEN",
    ):
        assert token in body, token


def main():
    data = build_data()
    columns, phi, mode_columns, t, kernel, raw, closure = data[:7]
    check_naked_quotient(phi, mode_columns, t, kernel)
    check_complements(phi, t, kernel)
    check_closure(columns, t, kernel, raw, closure)
    check_stabilization(columns, phi, t, kernel, closure, *data[7:])
    check_report()
    print({
        "naked_quotient_lowering": False,
        "mode_projection_escape_ranks": [4, 4],
        "orthogonal_complement_index": 37392,
        "lowering_closure_rank": 10,
        "minimal_triangular_stabilization_dimension": 6,
        "stabilized_relation_smith": "1^10",
        "stabilized_endpoint_smith": "1^13,2",
        "stabilized_quotient_gram_determinant": 4,
        "uniform_weighted_frame": "OPEN",
        "SCHANUEL_PROVED": False,
    })


if __name__ == "__main__":
    main()
