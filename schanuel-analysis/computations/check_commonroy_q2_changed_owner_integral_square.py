#!/usr/bin/env python3
"""Exact finite changed-owner pushout square for the q=2 packet."""

from pathlib import Path

import sympy as sp

from check_commonroy_q2_typed_mixed_corner_closure import build_corner
from check_commonroy_q2_quotient_stabilization import (
    flint_matrix,
    integral_kernel,
    saturated_columns,
    smith_factors,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-CHANGED-OWNER-INTEGRAL-SQUARE-AUDIT.md"


def quotient_map(relation):
    """Return Q with kernel equal to a primitive full-column relation."""
    hnf, transform = flint_matrix(relation).hnf(transform=True)
    hnf = sp.Matrix(
        hnf.nrows(), hnf.ncols(), lambda i, j: int(hnf[i, j])
    )
    transform = sp.Matrix(
        transform.nrows(), transform.ncols(),
        lambda i, j: int(transform[i, j]),
    )
    rank = relation.cols
    assert hnf[:rank, :] == sp.eye(rank)
    assert hnf[rank:, :] == sp.zeros(relation.rows - rank, rank)
    assert abs(int(transform.det())) == 1
    quotient = transform[rank:, :]
    assert quotient * relation == sp.zeros(relation.rows - rank, rank)
    return quotient, transform


def induced_lowering(edge, source_lowering):
    """Find an integral target lowering S with S*edge=edge*T."""
    hnf, transform = flint_matrix(edge).hnf(transform=True)
    hnf = sp.Matrix(
        hnf.nrows(), hnf.ncols(), lambda i, j: int(hnf[i, j])
    )
    transform = sp.Matrix(
        transform.nrows(), transform.ncols(),
        lambda i, j: int(transform[i, j]),
    )
    nonzero = [
        row for row in range(hnf.rows)
        if any(hnf[row, column] for column in range(hnf.cols))
    ]
    basis = hnf[nonzero, :]
    assert basis.rows == basis.cols == edge.cols
    rows = []
    for row in range(edge.rows):
        coordinates = (edge * source_lowering)[row, :] * basis.inv()
        assert all(value.q == 1 for value in coordinates)
        rows.append(coordinates * transform[nonzero, :])
    target_lowering = sp.Matrix.vstack(*rows)
    assert target_lowering * edge == edge * source_lowering
    return target_lowering


def primitive_completion(columns):
    """Complete primitive columns to a unimodular square basis."""
    hnf, transform = flint_matrix(columns).hnf(transform=True)
    hnf = sp.Matrix(
        hnf.nrows(), hnf.ncols(), lambda i, j: int(hnf[i, j])
    )
    transform = sp.Matrix(
        transform.nrows(), transform.ncols(),
        lambda i, j: int(transform[i, j]),
    )
    assert hnf[:columns.cols, :] == sp.eye(columns.cols)
    assert hnf[columns.cols:, :] == sp.zeros(
        columns.rows - columns.cols, columns.cols
    )
    basis = transform.inv()
    assert basis[:, :columns.cols] == columns
    assert abs(int(basis.det())) == 1
    return basis


def main():
    maps, lowering, levels, relation, corners, _, _ = build_corner()
    edges = [maps[mode].col_join(corners[mode]) for mode in range(2)]
    f0, f1 = edges
    k0, k1 = integral_kernel(f0), integral_kernel(f1)

    expected_k0 = sp.zeros(12, 1)
    expected_k0[1, 0] = expected_k0[10, 0] = 1
    expected_k1 = sp.zeros(12, 2)
    expected_k1[0, 0] = expected_k1[9, 0] = 1
    expected_k1[3, 1] = expected_k1[11, 1] = 1
    expected_k1[4, 1] = -2
    assert k0 == expected_k0
    assert k1 == expected_k1
    assert k0.row_join(k1).rank() == 3
    assert smith_factors(k0.row_join(k1)) == (1, 1, 1)

    # The raw pushout is free, but its common path kills K0+K1.
    raw_relation = f0.col_join(-f1)
    assert smith_factors(raw_relation) == (1,) * 12
    raw_quotient, _ = quotient_map(raw_relation)
    raw_j0 = raw_quotient[:, :f0.rows]
    raw_j1 = raw_quotient[:, f0.rows:]
    raw_path = raw_j0 * f0
    assert raw_path == raw_j1 * f1
    assert raw_path.rank() == 9
    assert integral_kernel(raw_path).rank() == 3
    assert smith_factors(raw_path) == (1,) * 6 + (2, 2, 2)

    # Minimal homogeneous T-stable supplements.
    identity = sp.eye(12)
    u0 = identity[[1, 5], :]
    u1 = identity[[0, 4, 8], :]
    m0 = sp.Matrix([[0, -2], [0, 0]])
    m1 = sp.Matrix([[0, -1, 0], [0, 0, -4], [0, 0, 0]])
    assert u0 * lowering == m0 * u0
    assert u1 * lowering == m1 * u1
    assert [levels[index] for index in (1, 5)] == [0, 1]
    assert [levels[index] for index in (0, 4, 8)] == [0, 1, 2]
    assert (u0 * k0).rank() == 1
    assert (u1 * k1).rank() == 2

    # Symbolic minimality identities: detection forces successors in new levels.
    level_zero = [0, 1, 2, 9, 10]
    symbols = sp.symbols("a0:5")
    row = sp.zeros(1, 12)
    for coefficient, index in zip(symbols, level_zero):
        row[0, index] = coefficient
    assert (row * lowering)[0, 5] == -2 * (row * k0)[0, 0]
    assert (row * lowering)[0, 4] == -(row * k1)[0, 0]
    assert (row * lowering**2)[0, 8] == 4 * (row * k1)[0, 0]

    g0, g1 = f0.col_join(u0), f1.col_join(u1)
    assert [g0.rank(), g1.rank()] == [12, 12]
    assert smith_factors(g0) == (1,) * 12
    assert smith_factors(g1) == (1,) * 9 + (2, 2, 2)

    square_relation = g0.col_join(-g1)
    assert square_relation.shape == (47, 12)
    assert smith_factors(square_relation) == (1,) * 12
    quotient, transform = quotient_map(square_relation)
    assert quotient.shape == (35, 47)
    j0 = quotient[:, :g0.rows]
    j1 = quotient[:, g0.rows:]
    assert j0.rank() == g0.rows
    assert j1.rank() == g1.rows
    common_path = j0 * g0
    assert common_path == j1 * g1
    assert common_path.rank() == 12
    assert smith_factors(common_path) == (1,) * 9 + (2, 2, 2)
    assert smith_factors(j0) == (1,) * 20 + (2, 2, 2)
    assert smith_factors(j1) == (1,) * 24

    # Lowering descends along both partners and through the quotient.
    s0 = induced_lowering(g0, lowering)
    s1 = induced_lowering(g1, lowering)
    assert s0**3 == sp.zeros(g0.rows)
    assert s1**3 == sp.zeros(g1.rows)
    ambient_lowering = sp.diag(s0, s1)
    assert ambient_lowering * square_relation == square_relation * lowering
    right_inverse = transform.inv()[:, 12:]
    assert quotient * right_inverse == sp.eye(35)
    pushout_lowering = quotient * ambient_lowering * right_inverse
    assert all(value.q == 1 for value in pushout_lowering)
    assert pushout_lowering * quotient == quotient * ambient_lowering
    assert pushout_lowering**3 == sp.zeros(35)

    # Compress the universal pushout to the theoretical minimum rank 24.
    saturation1 = saturated_columns(g1)
    assert smith_factors(saturation1) == (1,) * 12
    pivots = list(saturation1.T.rref()[1])
    inclusion1 = saturation1[pivots, :].inv() * g1[pivots, :]
    assert all(value.q == 1 for value in inclusion1)
    assert smith_factors(inclusion1) == (1,) * 9 + (2, 2, 2)
    saturation_lowering = inclusion1 * lowering * inclusion1.inv()
    assert all(value.q == 1 for value in saturation_lowering)
    assert saturation_lowering**3 == sp.zeros(12)

    basis1 = primitive_completion(saturation1)
    complement1 = basis1[:, 12:]
    basis0 = primitive_completion(g0)
    assert basis0[:, :12] == g0
    assert basis0[:, 12:].cols == 11

    minimal_j1 = sp.eye(24)
    minimal_j0 = g1.row_join(complement1[:, :11]) * basis0.inv()
    assert all(value.q == 1 for value in minimal_j0)
    assert minimal_j0.shape == (24, 23)
    assert minimal_j0.rank() == 23
    assert minimal_j0 * g0 == g1
    assert smith_factors(minimal_j0) == (1,) * 20 + (2, 2, 2)
    assert smith_factors(minimal_j1) == (1,) * 24
    minimal_path = minimal_j0 * g0
    assert minimal_path == minimal_j1 * g1
    assert smith_factors(minimal_path) == (1,) * 9 + (2, 2, 2)

    minimal_s0 = basis0 * sp.diag(lowering, sp.zeros(11)) * basis0.inv()
    minimal_sd = basis1 * sp.diag(saturation_lowering, sp.zeros(12)) * basis1.inv()
    assert all(value.q == 1 for value in minimal_s0)
    assert all(value.q == 1 for value in minimal_sd)
    assert minimal_s0 * g0 == g0 * lowering
    assert minimal_sd * g1 == g1 * lowering
    assert minimal_sd * minimal_j0 == minimal_j0 * minimal_s0
    assert minimal_s0**3 == sp.zeros(23)
    assert minimal_sd**3 == sp.zeros(24)

    owner_loss = corners[0].row_join(corners[1]) * relation
    assert smith_factors(owner_loss) == (1, 1, 2, 2)

    finite_scalar = sp.Integer(1)
    assert finite_scalar != 0
    assert minimal_path == finite_scalar * (minimal_j1 * g1)

    body = REPORT.read_text(encoding="utf-8")
    for token in (
        "MINIMAL UNTYPED SUPPLEMENT DIMENSIONS                      (1,2)",
        "MINIMAL T/WINDOW-TYPED SUPPLEMENT DIMENSIONS               (2,3)",
        "INTEGRAL FOUR-NODE PUSHOUT SQUARE                          CLOSED FINITELY",
        "MINIMAL COMMON OWNER RANK                                 24",
        "COMMON PATH PRIMITIVE                                      FALSE: (Z/2)^3",
        "NONZERO FINITE SQUARE SCALAR                               1",
        "RH MATCHED / ADJOINT / RALLIS SQUARE                       OPEN",
        "UNIFORM q,N OWNER COST / NEAR-ISOMETRY / HS / G1           OPEN",
    ):
        assert token in body, token

    print({
        "raw_pushout_rank": 30,
        "raw_common_path_rank": 9,
        "raw_common_path_kernel_rank": 3,
        "minimal_untyped_supplements": [1, 2],
        "minimal_typed_supplements": [2, 3],
        "universal_pushout_rank": 35,
        "minimal_common_owner_rank": 24,
        "partner_maps_injective": True,
        "common_path_rank": minimal_path.rank(),
        "common_path_smith": list(smith_factors(minimal_path)),
        "common_path_primitive": False,
        "finite_square_scalar": int(finite_scalar),
        "rh_matched_square": False,
        "uniform_frame": False,
        "g1_proved": False,
        "SCHANUEL_PROVED": False,
        "COMMONROY_Q2_CHANGED_OWNER_INTEGRAL_SQUARE": "PASS",
    })


if __name__ == "__main__":
    main()
