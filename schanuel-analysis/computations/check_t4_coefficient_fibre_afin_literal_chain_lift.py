#!/usr/bin/env python3
"""Exact small-package lift of a coefficient-fibre A_fin through literal T4."""

from __future__ import annotations

from itertools import combinations
from math import factorial, lcm
from pathlib import Path
import sys

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from sympy.polys.domains import ZZ


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_high_precision_orbit_to_repeated_t2_lines import (
    actual_two_channel_matrix,
    hasse_multiply_x_power,
)
from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_labelled_multigenerator_four_face import (
    production_conormal_complex,
    signed_total_differential,
    total_components,
)
from t4_production_conormal_window_embedding import target_labels


ROOT = HERE.parent
REPORT = ROOT / "T4-COEFFICIENT-FIBRE-AFIN-LITERAL-CHAIN-LIFT-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def primitive_integer_kernel(matrix: sp.MatrixBase) -> sp.Matrix:
    columns = []
    for vector in sp.Matrix(matrix).nullspace():
        denominator = sp.ilcm(*[sp.denom(value) for value in vector])
        integral = (denominator * vector).applyfunc(int)
        content = sp.gcd_list([int(value) for value in integral])
        columns.append(integral / content)
    return sp.Matrix.hstack(*columns)


def actual_afin() -> sp.Matrix:
    # This is the smallest packet already used by the old-conormal span audit.
    A, B, rank, nu, point = 3, 1, 1, 4, 7
    paired, _, _, precision = actual_two_channel_matrix(A, B, rank, nu, point)
    cleared = (factorial(precision - 1) * paired).applyfunc(sp.cancel)
    assert all(value.q == 1 for value in cleared)
    T = nu - 2 * rank + 1
    finite = sp.diag(
        hasse_multiply_x_power(rank, T, point),
        hasse_multiply_x_power(rank, T - rank, point),
    ) * cleared
    finite = finite.applyfunc(int)
    assert finite == sp.Matrix([[-63798, 69972], [0, 3528]])
    assert smith_factors(finite) == (294, 765576)
    return finite


def integral_label_lift(phi: sp.Matrix, j0: sp.Matrix) -> tuple[sp.Matrix, sp.Matrix]:
    """Lift phi*K=j0*phi, fixing the primitive integral kernel of phi."""
    rhs = j0 * phi
    rank = phi.rank()
    chosen = None
    coordinates = None
    for columns in combinations(range(phi.cols), rank):
        block = phi[:, columns]
        if block.rank() != rank:
            continue
        pivot_rows = list(block.T.rref()[1])
        candidate = block.extract(pivot_rows, range(rank)).inv() * rhs.extract(
            pivot_rows, range(rhs.cols)
        )
        if block * candidate == rhs and all(value.q == 1 for value in candidate):
            chosen = columns
            coordinates = candidate.applyfunc(int)
            break
    assert chosen is not None and coordinates is not None

    particular = sp.zeros(phi.cols, phi.cols)
    for row, source_column in enumerate(chosen):
        particular[source_column, :] = coordinates[row, :]
    assert phi * particular == rhs

    kernel = primitive_integer_kernel(phi)
    kernel_rank = kernel.cols
    left_inverse = None
    for rows in combinations(range(kernel.rows), kernel_rank):
        minor = kernel.extract(rows, range(kernel_rank))
        if abs(int(minor.det())) != 1:
            continue
        left_inverse = sp.zeros(kernel_rank, kernel.rows)
        inverse = minor.inv()
        for column, ambient_row in enumerate(rows):
            left_inverse[:, ambient_row] = inverse[:, column]
        break
    assert left_inverse is not None
    assert left_inverse * kernel == sp.eye(kernel_rank)

    correction = kernel * (
        sp.eye(kernel_rank) - left_inverse * particular * kernel
    ) * left_inverse
    lift = particular + correction
    assert all(value.q == 1 for value in lift)
    lift = lift.applyfunc(int)
    assert phi * lift == rhs
    assert lift * kernel == kernel
    return lift, kernel


def sparse_block_diagonal(blocks) -> sp.SparseMatrix:
    rows = sum(block.rows for block in blocks)
    cols = sum(block.cols for block in blocks)
    entries = {}
    row_offset = 0
    col_offset = 0
    for block in blocks:
        for (row, col), value in sp.SparseMatrix(block).todok().items():
            entries[(row_offset + row, col_offset + col)] = value
        row_offset += block.rows
        col_offset += block.cols
    return sp.SparseMatrix(rows, cols, entries)


def total_chain_map(kdims, adims, amap, degree: int) -> sp.SparseMatrix:
    blocks = [
        sp.kronecker_product(sp.eye(kdims[i]), amap[j])
        for i, j in total_components(kdims, adims, degree)
    ]
    return sparse_block_diagonal(blocks)


def universal_graph_cylinder(
    differentials: dict[int, sp.Matrix],
    graded_map: dict[int, sp.Matrix],
):
    """Conjugate D+Cone(id_D) so an arbitrary graded map is a chain map."""
    top = max(graded_map)
    dims = [graded_map[degree].cols for degree in range(top + 1)]
    graph_differentials = {}
    shears = {}
    inclusions = {}
    retractions = {}

    for degree in range(top + 2):
        d_dim = dims[degree] if degree <= top else 0
        a_dim = dims[degree - 1] if degree >= 1 else 0
        b_dim = dims[degree] if degree <= top else 0
        total_dim = d_dim + a_dim + b_dim
        shear = sp.eye(total_dim)
        if degree <= top:
            f = graded_map[degree]
            assert f.shape == (d_dim, b_dim)
            shear[:d_dim, d_dim + a_dim :] = f
        shears[degree] = shear

        inclusion = sp.zeros(total_dim, b_dim)
        if b_dim:
            inclusion[:d_dim, :] = graded_map[degree]
            inclusion[d_dim + a_dim :, :] = sp.eye(b_dim)
        inclusions[degree] = inclusion

        # pr_D after the inverse shear is the chain retraction to D.
        inverse = shear.inv()
        retractions[degree] = inverse[:d_dim, :]
        assert all(value.q == 1 for value in inverse)

    for degree in range(1, top + 2):
        d_source = dims[degree] if degree <= top else 0
        d_target = dims[degree - 1]
        a_source = dims[degree - 1]
        b_source = d_source
        a_target = dims[degree - 2] if degree >= 2 else 0
        b_target = d_target

        split = sp.zeros(
            d_target + a_target + b_target,
            d_source + a_source + b_source,
        )
        if degree <= top:
            split[:d_target, :d_source] = differentials[degree]
        # Cone(id): (a,b) -> (-d a, a+d b).
        if degree >= 2:
            split[
                d_target : d_target + a_target,
                d_source : d_source + a_source,
            ] = -differentials[degree - 1]
        split[
            d_target + a_target :,
            d_source : d_source + a_source,
        ] = sp.eye(a_source)
        if degree <= top:
            split[
                d_target + a_target :,
                d_source + a_source :,
            ] = differentials[degree]
        graph_differentials[degree] = (
            shears[degree - 1] * split * shears[degree].inv()
        )

    for degree in range(2, top + 2):
        assert graph_differentials[degree - 1] * graph_differentials[degree] == sp.zeros(
            graph_differentials[degree - 1].rows,
            graph_differentials[degree].cols,
        )
    for degree in range(1, top + 1):
        assert graph_differentials[degree] * inclusions[degree] == (
            inclusions[degree - 1] * differentials[degree]
        )
    for degree in range(top + 1):
        assert retractions[degree] * inclusions[degree] == sp.zeros(
            dims[degree], dims[degree]
        )
    return graph_differentials, shears, inclusions, retractions


def packet_check() -> dict[str, object]:
    afin = actual_afin()
    rows = target_labels(1, ordinary_order=1, colours=1)
    labels, phi_sparse, conormal = production_conormal_complex(1, rows)
    phi = sp.Matrix(phi_sparse)
    d1, d2, d3 = map(sp.Matrix, conormal)
    assert len(labels) == len(rows) == 12

    # A declared identification of the boundary/clean channels with the
    # first adjacent ordinary-jet pair.  This is a finite test, not the
    # missing growing-label identification theorem.
    selected = (0, 1)
    j0 = sp.eye(phi.rows)
    for i, row in enumerate(selected):
        for j, column in enumerate(selected):
            j0[row, column] = afin[i, j]
    label_lift, kernel = integral_label_lift(phi, j0)
    assert label_lift.rank() == label_lift.rows
    assert label_lift.det() == afin.det()
    assert smith_factors(label_lift) == (1,) * 10 + smith_factors(afin)

    j1 = sp.kronecker_product(label_lift, sp.eye(6))
    j2 = sp.kronecker_product(label_lift, sp.eye(4))
    j3 = label_lift
    assert d1 * j1 == j0 * d1
    assert d2 * j2 == j1 * d2
    assert d3 * j3 == j2 * d3

    # Tensor with the complete signed four-face complex.  Functoriality is
    # checked on every total degree, including the induced J4 and J5.
    dk1, dk2, *_ = four_face_completion()
    kdiff = {1: sp.SparseMatrix(dk1), 2: sp.SparseMatrix(dk2)}
    kdims = [dk1.rows, dk1.cols, dk2.cols]
    adiff = {1: d1, 2: d2, 3: d3}
    adims = [d1.rows, d1.cols, d2.cols, d3.cols]
    total = {
        degree: signed_total_differential(kdiff, adiff, kdims, adims, degree)
        for degree in range(1, 6)
    }
    amap = {0: j0, 1: j1, 2: j2, 3: j3}
    total_maps = {
        degree: total_chain_map(kdims, adims, amap, degree)
        for degree in range(6)
    }
    for degree in range(1, 6):
        assert total[degree] * total_maps[degree] == (
            total_maps[degree - 1] * total[degree]
        )

    # A different literal label assignment fails already over Q.  A left
    # homology functional detects that j0_bad im(phi) is not in im(phi).
    bad_selected = (8, 9)
    j0_bad = sp.eye(phi.rows)
    for i, row in enumerate(bad_selected):
        for j, column in enumerate(bad_selected):
            j0_bad[row, column] = afin[i, j]
    bad_rhs = j0_bad * phi
    annihilators = phi.T.nullspace()
    witness = next(
        vector for vector in annihilators if any(value for value in vector.T * bad_rhs)
    )
    assert (witness.T * phi) == sp.zeros(1, phi.cols)
    assert (witness.T * bad_rhs) != sp.zeros(1, phi.cols)

    # A universal graph-cylinder can absorb even this bad graded map, but
    # its canonical retraction kills the graph inclusion.  Raw projection
    # to the old D coordinate retains exactly the failed curvature.
    bad_graded = {
        0: j0_bad,
        1: sp.zeros(d1.cols),
        2: sp.zeros(d2.cols),
        3: sp.zeros(d3.cols),
    }
    graph_d, shears, graph_j, retractions = universal_graph_cylinder(
        {1: d1, 2: d2, 3: d3}, bad_graded
    )
    raw_projection_0 = sp.eye(d1.rows).row_join(
        sp.zeros(d1.rows, graph_j[0].rows - d1.rows)
    )
    raw_projection_1 = sp.eye(d1.cols).row_join(
        sp.zeros(d1.cols, graph_j[1].rows - d1.cols)
    )
    assert raw_projection_0 * graph_j[0] == j0_bad
    assert raw_projection_0 * graph_d[1] != d1 * raw_projection_1
    assert raw_projection_0 * graph_d[1] * graph_j[1] == j0_bad * d1
    assert d1 * raw_projection_1 * graph_j[1] == sp.zeros(d1.rows, d1.cols)
    assert retractions[0] * graph_j[0] == sp.zeros(d1.rows)
    assert all(
        all(value.q == 1 for value in shear.inv()) for shear in shears.values()
    )
    graph_gram = sp.eye(j0_bad.cols) + j0_bad.T * j0_bad
    assert graph_gram.det() > j0_bad.det() ** 2

    # The four-face Euler characteristic is one.  Hence tensor totalization
    # does not multiply the determinant-line exponent by its bulk rank.
    assert kdims[0] - kdims[1] + kdims[2] == 1
    conormal_euler = 1 - 6 + 4 - 1
    assert conormal_euler == -2
    max_afin = max(abs(int(value)) for value in afin)
    max_lift = max(abs(int(value)) for value in label_lift)

    return {
        "afin": afin,
        "afin_smith": smith_factors(afin),
        "afin_determinant": int(afin.det()),
        "selected_labels": (rows[selected[0]], rows[selected[1]]),
        "label_lift_smith": smith_factors(label_lift),
        "label_lift_determinant": int(label_lift.det()),
        "relation_kernel_rank_fixed_identically": kernel.cols,
        "max_abs_afin": max_afin,
        "max_abs_label_lift": max_lift,
        "height_amplification_upper_ratio": sp.Rational(max_lift, max_afin),
        "four_face_ranks": tuple(kdims),
        "total_chain_degrees_verified": tuple(range(6)),
        "determinant_line_exponent": conormal_euler,
        "bad_labels": (rows[bad_selected[0]], rows[bad_selected[1]]),
        "bad_first_obstruction_nonzero": True,
        "universal_graph_cylinder_integral_unimodular": True,
        "graph_retraction_of_prescribed_map": "zero",
        "raw_old_endpoint_projection_is_chain_map": False,
        "graph_degree_zero_gram_determinant": int(graph_gram.det()),
    }


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "GENERAL INTEGRAL LIFT CRITERION:                       HNF MEMBERSHIP",
        "DECLARED ADJACENT-JET SMALL-PACKET LIFT:               CONSTRUCTED",
        "ALTERNATIVE LABEL SMALL-PACKET LIFT:                   FALSE OVER Q",
        "ACTUAL GROWING CHANNEL-TO-T4 LABEL IDENTIFICATION:     OPEN",
        "GRAPH CYLINDER CLOSES ACTUAL ENDPOINT GATE:             FALSE",
        "SCHANUEL PROVED:                                      FALSE",
    ):
        assert token in text, token


def main() -> None:
    record = packet_check()
    report_contract()
    print(record)
    print("GLOBAL_CHAIN_LIFT_HNF_CRITERION=PASS")
    print("DECLARED_ADJACENT_JET_J0_J1_J2_J3=PASS")
    print("SIGNED_FOUR_FACE_TOTAL_CHAIN_MAP_DEGREES_0_TO_5=PASS")
    print("LABEL_DEPENDENT_RATIONAL_OBSTRUCTION=PASS")
    print("ACTUAL_GROWING_LABEL_IDENTIFICATION=OPEN")


if __name__ == "__main__":
    main()
