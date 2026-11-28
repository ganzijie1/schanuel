"""Actual-labelled multigenerator conormal endpoint with all four faces.

This finite exact checker combines three previously separate objects:

* the genuine coefficient-Toeplitz production matrix Phi_q;
* the length-three conormal/syzygy complex for
  I=(V-U^2,W-UV) and delta=d_U+V d_V+W d_W;
* the complete split signed four-face complex.

The conormal complex is specialized at the honest quotient point
(U,V,W)=(3,9,27).  Its first differential is then composed with Phi_q,
and the result is totalized with the four-face complex.  Thus square-zero,
Smith, the primary consumer, and column norms all refer to one literal
integer endpoint matrix.  This is only a finite two-generator instance.
"""

from __future__ import annotations

from math import prod

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from crc_wmtt_four_face_totalization import four_face_completion
from t4_multigenerator_conormal_syzygy import U, V, W, cell_matrices
from t4_production_conormal_window_embedding import (
    forward_closure,
    production_matrix,
    source_labels,
    target_labels,
)


ROLES_1 = (
    "shifted_f",
    "shifted_g",
    "static_f",
    "static_g",
    "returned_f",
    "returned_g",
)
ROLES_2 = ("principal_f", "principal_g", "syzygy_lift", "static_syzygy")


def sparse(matrix: sp.MatrixBase) -> sp.SparseMatrix:
    return sp.SparseMatrix(matrix)


def direct_sum_repeat(block: sp.MatrixBase, copies: int) -> sp.SparseMatrix:
    rows, cols = block.shape
    entries: dict[tuple[int, int], sp.Expr] = {}
    for copy in range(copies):
        for (row, col), value in sparse(block).todok().items():
            entries[(copy * rows + row, copy * cols + col)] = value
    return sp.SparseMatrix(copies * rows, copies * cols, entries)


def evaluated_conormal_cell(point: int = 3):
    symbolic = cell_matrices(0)
    substitution = {U: point, V: point**2, W: point**3}
    numeric = tuple(sparse(matrix.subs(substitution)) for matrix in symbolic)
    c1, c2, c3 = numeric
    assert c1 * c2 == sp.zeros(1, 4)
    assert c2 * c3 == sp.zeros(6, 1)
    assert list(c1) == [point**2 - 2 * point, -point**2, 0, 0,
                        -(point**2 - 2 * point), point**2]
    assert sp.gcd_list([int(value) for value in c1]) == point
    return symbolic, numeric


def production_conormal_complex(q: int, rows, point: int = 3):
    """Return A3 -> A2 -> A1 -> A0 with d1 composed with actual Phi_q."""
    columns = source_labels(q, modes=2, orders=3)
    phi = sparse(production_matrix(rows, columns))
    _, (c1, c2, c3) = evaluated_conormal_cell(point)
    count = len(columns)

    # Each source label carries one complete six/four/one conormal complex.
    # The first map sends its six role columns through the corresponding
    # genuine production column.
    entries: dict[tuple[int, int], int] = {}
    for label_index in range(count):
        for (row, _), pvalue in phi[:, label_index].todok().items():
            for role, cvalue in enumerate(c1):
                if cvalue:
                    entries[(row, 6 * label_index + role)] = int(pvalue * cvalue)
    d1 = sp.SparseMatrix(phi.rows, 6 * count, entries)
    d2 = direct_sum_repeat(c2, count)
    d3 = direct_sum_repeat(c3, count)
    assert d1 * d2 == sp.zeros(d1.rows, d2.cols)
    assert d2 * d3 == sp.zeros(d2.rows, d3.cols)
    return columns, phi, (d1, d2, d3)


def total_components(kdims, adims, degree: int):
    return [
        (i, degree - i)
        for i in range(len(kdims))
        if 0 <= degree - i < len(adims)
    ]


def signed_total_differential(kdiff, adiff, kdims, adims, degree: int):
    """Matrix Tot_degree -> Tot_(degree-1), with dK+(-1)^i dA."""
    source = total_components(kdims, adims, degree)
    target = total_components(kdims, adims, degree - 1)
    source_offsets = {}
    target_offsets = {}
    offset = 0
    for component in source:
        source_offsets[component] = offset
        offset += kdims[component[0]] * adims[component[1]]
    cols = offset
    offset = 0
    for component in target:
        target_offsets[component] = offset
        offset += kdims[component[0]] * adims[component[1]]
    rows = offset
    entries: dict[tuple[int, int], sp.Expr] = {}

    def place(block, row0, col0, sign=1):
        for (row, col), value in sparse(block).todok().items():
            key = (row0 + row, col0 + col)
            entries[key] = entries.get(key, 0) + sign * value

    for i, j in source:
        col0 = source_offsets[(i, j)]
        if i > 0:
            block = sp.kronecker_product(kdiff[i], sp.eye(adims[j]))
            place(block, target_offsets[(i - 1, j)], col0)
        if j > 0:
            block = sp.kronecker_product(sp.eye(kdims[i]), adiff[j])
            place(block, target_offsets[(i, j - 1)], col0, -1 if i % 2 else 1)
    return sp.SparseMatrix(rows, cols, {key: value for key, value in entries.items() if value})


def smith_factors(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.rows, normal.cols))
        if normal[i, i]
    ]


def column_one_norm(matrix: sp.MatrixBase, column: int) -> int:
    return sum(abs(int(value)) for value in matrix[:, column])


def main() -> None:
    q_left, q_right = 1, 2
    rows = target_labels(q_right, ordinary_order=1, colours=1)
    left_labels, left_phi, left_a = production_conormal_complex(q_left, rows)
    right_labels, right_phi, right_a = production_conormal_complex(q_right, rows)

    # Literal adjacent equality is checked in the global target basis.  The
    # full common set agrees, while endpoint cancellation is restricted to
    # the common cells outside the genuine forward Spencer collar.
    right_index = {label: i for i, label in enumerate(right_labels)}
    for left_index, label in enumerate(left_labels):
        rindex = right_index[label]
        assert left_phi[:, left_index] == right_phi[:, rindex]
        assert left_a[0][:, 6 * left_index : 6 * left_index + 6] == right_a[0][
            :, 6 * rindex : 6 * rindex + 6
        ]
    added = set(right_labels) - set(left_labels)
    collar = forward_closure(added, set(right_labels))
    surviving_common = sorted(set(left_labels) - collar)
    assert len(collar) == 12 and len(surviving_common) == 6
    for label in surviving_common:
        li, ri = left_labels.index(label), right_index[label]
        assert left_a[0][:, 6 * li : 6 * li + 6] == right_a[0][
            :, 6 * ri : 6 * ri + 6
        ]

    d_k1, d_k2, _, _, _, lower, upper = four_face_completion()
    kdiff = {1: sparse(d_k1), 2: sparse(d_k2)}
    kdims = [d_k1.rows, d_k1.cols, d_k2.cols]
    d_a1, d_a2, d_a3 = right_a
    adiff = {1: d_a1, 2: d_a2, 3: d_a3}
    adims = [d_a1.rows, d_a1.cols, d_a2.cols, d_a3.cols]
    total = {
        degree: signed_total_differential(
            kdiff, adiff, kdims, adims, degree
        )
        for degree in range(1, len(kdims) + len(adims) - 1)
    }
    for degree in range(2, len(kdims) + len(adims) - 1):
        product_matrix = total[degree - 1] * total[degree]
        assert product_matrix.nnz() == 0

    endpoint = total[1]
    factors = smith_factors(endpoint)
    rank_q = len(factors)
    expected = [1] * (8 * len(rows)) + [3] * 13 + [6]
    assert factors == expected
    assert rank_q == 142 and endpoint.rows == 144

    # The same endpoint has a genuine primary component.  Rank loss modulo
    # 3 counts the fourteen invariant factors divisible by 3; it cannot be
    # explained by the two free quotient coordinates.
    rank_mod_3 = sp.polys.matrices.DomainMatrix.from_Matrix(endpoint).convert_to(
        sp.GF(3)
    ).rank()
    assert rank_mod_3 == 128
    assert rank_q - rank_mod_3 == 14
    primary_order = prod(factor for factor in factors if factor > 1)
    assert primary_order == 2 * 3**14

    # An explicit order-three class and consumer live in this same matrix.
    # The first conormal role has coefficient 3, so its endpoint column is
    # 3 times the first genuine Phi column in the constant K coordinate.
    torsion_class = sp.zeros(endpoint.rows, 1)
    torsion_class[: len(rows), 0] = right_phi[:, 0]
    assert endpoint[:, 0] == 3 * torsion_class
    # Modulo 3, relation columns vanish and four-face columns have no support
    # on the constant K block.  Hence this class is not already a boundary.
    assert all(int(value) % 3 == 0 for value in endpoint[: len(rows), :])
    witness_row = next(
        row for row in range(len(rows)) if int(torsion_class[row, 0]) % 3
    )
    inverse = pow(int(torsion_class[witness_row, 0]) % 3, -1, 3)
    consumer = sp.zeros(1, endpoint.rows)
    consumer[0, witness_row] = inverse
    assert all(int(value) % 3 == 0 for value in consumer * endpoint)
    assert int((consumer * torsion_class)[0]) % 3 == 1

    # Column norms use this endpoint, not a separately normalized model.
    endpoint_norms = [column_one_norm(endpoint, column) for column in range(endpoint.cols)]
    relation_norms = [column_one_norm(d_a1, column) for column in range(d_a1.cols)]
    phi_norms = [column_one_norm(right_phi, column) for column in range(right_phi.cols)]
    c1_norms = [3, 9, 0, 0, 3, 9]
    for label_index, phi_norm in enumerate(phi_norms):
        for role, scalar_norm in enumerate(c1_norms):
            assert relation_norms[6 * label_index + role] == phi_norm * scalar_norm
    assert max(endpoint_norms) == max(relation_norms)

    print(
        {
            "prime": "(V-U^2,W-UV)",
            "evaluation_point": (3, 9, 27),
            "actual_production_parameters": {
                "q_left": q_left,
                "q_right": q_right,
                "modes": 2,
                "euler_orders": 3,
                "ordinary_order": 1,
                "colours": 1,
            },
            "actual_phi_shape": right_phi.shape,
            "conormal_complex_dimensions_A3_A2_A1_A0": (
                adims[3], adims[2], adims[1], adims[0]
            ),
            "four_faces_lower_upper": (len(lower), len(upper)),
            "signed_total_dimensions_T5_to_T0": tuple(
                total[degree].cols
                for degree in range(len(total), 0, -1)
            ) + (endpoint.rows,),
            "signed_total_d_squared_zero": True,
            "single_endpoint_matrix_shape": endpoint.shape,
            "adjacent_all_common_labels_literal": len(left_labels),
            "forward_collar_cells": len(collar),
            "adjacent_cancellable_common_cells": len(surviving_common),
            "adjacent_cancellable_role_columns": 6 * len(surviving_common),
            "endpoint_smith_factors": tuple(factors),
            "quotient_free_rank": endpoint.rows - rank_q,
            "rank_over_F3": rank_mod_3,
            "nontrivial_primary_torsion": "(Z/3)^13 plus Z/6",
            "torsion_order": primary_order,
            "explicit_order_three_class_and_consumer": True,
            "maximum_endpoint_column_l1_norm": max(endpoint_norms),
            "column_norm_product_identity": True,
            "same_matrix_for_square_zero_smith_consumer_norms": True,
            "higher_conormal_jets_verified": False,
            "arbitrary_prime_claimed": False,
            "gate_g_closed": False,
            "gate_i_closed": False,
        }
    )
    print("ACTUAL_LABELLED_MULTIGENERATOR_FOUR_FACE=PASS")


if __name__ == "__main__":
    main()
