"""Production-labelled Hasse--Koszul totalization for a fixed regular sequence.

The construction keeps three structures separate:

* the genuine coefficient-Toeplitz production map Phi_q;
* the all-order Hasse prolongation of the Koszul complex K(f);
* the Spencer return across adjacent production windows.

Phi_q and J_h(K(f)) are totalized as honest chain complexes.  The Spencer
map is emitted as the R block of the adjacent-window interface; it is not
silently substituted for either chain differential.
"""

from __future__ import annotations

from itertools import combinations

import sympy as sp

from t4_generic_lci_conormal_hasse_bridge import hasse_differential
from t4_production_conormal_window_embedding import (
    forward_closure,
    production_matrix,
    returned_face_matrix,
    source_labels,
    target_labels,
)


def sparse(matrix: sp.MatrixBase) -> sp.SparseMatrix:
    return sp.SparseMatrix(matrix)


def is_zero(matrix: sp.MatrixBase) -> bool:
    return all(sp.expand(value) == 0 for value in matrix)


def wedge_rank(codimension: int, degree: int) -> int:
    return len(list(combinations(range(codimension), degree)))


def hasse_koszul(
    derivative_vectors: list[list[sp.Expr]], jet_order: int
) -> tuple[list[int], dict[int, sp.SparseMatrix]]:
    """Return J_h(K(f)) in the canonical Hasse/wedge basis."""

    codimension = len(derivative_vectors[0])
    if len(derivative_vectors) < jet_order + 1:
        raise ValueError("derivatives through jet_order are required")
    if any(len(vector) != codimension for vector in derivative_vectors):
        raise ValueError("all derivative vectors must have the same rank")
    dimensions = [
        (jet_order + 1) * wedge_rank(codimension, degree)
        for degree in range(codimension + 1)
    ]
    differentials = {
        degree: sparse(
            hasse_differential(derivative_vectors, degree, jet_order)
        )
        for degree in range(1, codimension + 1)
    }
    for degree in range(2, codimension + 1):
        assert is_zero(differentials[degree - 1] * differentials[degree])
    return dimensions, differentials


def components(p_dims: list[int], k_dims: list[int], total_degree: int):
    return [
        (p_degree, total_degree - p_degree)
        for p_degree in range(2)
        if 0 <= total_degree - p_degree < len(k_dims)
    ]


def total_differential(
    phi: sp.MatrixBase,
    k_dims: list[int],
    k_diff: dict[int, sp.MatrixBase],
    total_degree: int,
) -> sp.SparseMatrix:
    """Differential on Tot((P1 --Phi--> P0) tensor J_h(K(f)))."""

    p_dims = [phi.rows, phi.cols]
    source = components(p_dims, k_dims, total_degree)
    target = components(p_dims, k_dims, total_degree - 1)
    source_offsets: dict[tuple[int, int], int] = {}
    target_offsets: dict[tuple[int, int], int] = {}
    offset = 0
    for component in source:
        source_offsets[component] = offset
        offset += p_dims[component[0]] * k_dims[component[1]]
    columns = offset
    offset = 0
    for component in target:
        target_offsets[component] = offset
        offset += p_dims[component[0]] * k_dims[component[1]]
    rows = offset
    entries: dict[tuple[int, int], sp.Expr] = {}

    def place(block: sp.MatrixBase, row0: int, column0: int, sign: int = 1):
        for (row, column), value in sparse(block).todok().items():
            key = (row0 + row, column0 + column)
            entries[key] = entries.get(key, 0) + sign * value

    for p_degree, k_degree in source:
        column0 = source_offsets[(p_degree, k_degree)]
        if p_degree == 1:
            block = sp.kronecker_product(phi, sp.eye(k_dims[k_degree]))
            place(block, target_offsets[(0, k_degree)], column0)
        if k_degree > 0:
            block = sp.kronecker_product(
                sp.eye(p_dims[p_degree]), k_diff[k_degree]
            )
            place(
                block,
                target_offsets[(p_degree, k_degree - 1)],
                column0,
                -1 if p_degree == 1 else 1,
            )
    return sp.SparseMatrix(
        rows, columns, {key: value for key, value in entries.items() if value}
    )


def labelled_tensor_indices(
    labels: list[tuple[int, int, int]], fibre_dimension: int, selected: set
) -> list[int]:
    label_index = {label: index for index, label in enumerate(labels)}
    return [
        label_index[label] * fibre_dimension + fibre
        for label in sorted(selected)
        for fibre in range(fibre_dimension)
    ]


def derivation_iterates(
    generators: list[sp.Expr], variables: tuple[sp.Symbol, ...],
    vector_field: tuple[sp.Expr, ...], jet_order: int
) -> list[list[sp.Expr]]:
    current = [sp.expand(generator) for generator in generators]
    result = [current]
    for _ in range(jet_order):
        current = [
            sp.expand(sum(a * sp.diff(poly, x) for x, a in zip(variables, vector_field)))
            for poly in current
        ]
        result.append(current)
    return result


def main() -> None:
    # Non-tangent regular sequence, evaluated at an honest quotient point.
    u, v, w = sp.symbols("u v w")
    generators = [v - u**2, w - u * v]
    variables = (u, v, w)
    vector_field = (sp.Integer(1), v, w)
    point = {u: 2, v: 4, w: 8}
    jet_order = 2
    symbolic_derivatives = derivation_iterates(
        generators, variables, vector_field, jet_order
    )
    evaluated_derivatives = [
        [sp.expand(entry.subs(point)) for entry in vector]
        for vector in symbolic_derivatives
    ]
    assert evaluated_derivatives == [[0, 0], [0, -4], [2, -8]]

    symbolic_dims, symbolic_k = hasse_koszul(symbolic_derivatives, jet_order)
    evaluated_dims, evaluated_k = hasse_koszul(evaluated_derivatives, jet_order)
    assert symbolic_dims == evaluated_dims == [3, 6, 3]
    for degree in (1, 2):
        assert sparse(symbolic_k[degree].subs(point)) == evaluated_k[degree]

    q_left, q_right = 1, 2
    modes, euler_orders = 2, 3
    rows = target_labels(q_right, ordinary_order=1, colours=1)
    left_labels = source_labels(q_left, modes, euler_orders)
    right_labels = source_labels(q_right, modes, euler_orders)
    phi_left = sparse(production_matrix(rows, left_labels))
    phi_right = sparse(production_matrix(rows, right_labels))

    left_total = {
        degree: total_differential(
            phi_left, symbolic_dims, symbolic_k, degree
        )
        for degree in range(1, 4)
    }
    right_total = {
        degree: total_differential(
            phi_right, symbolic_dims, symbolic_k, degree
        )
        for degree in range(1, 4)
    }
    evaluated_total = {
        degree: total_differential(
            phi_right, evaluated_dims, evaluated_k, degree
        )
        for degree in range(1, 4)
    }
    for degree in (2, 3):
        assert is_zero(right_total[degree - 1] * right_total[degree])
    for degree in (1, 2, 3):
        assert sparse(right_total[degree].subs(point)) == evaluated_total[degree]

    # P/C/R interface.  P is the literal total differential.  C consists
    # of common label-bearing P1 tensor K_j summands outside the smallest
    # forward collar.  R is the actual Spencer return on that same fibre.
    left_set, right_set = set(left_labels), set(right_labels)
    added = right_set - left_set
    collar = forward_closure(added, right_set)
    common_bulk = left_set - collar
    assert len(collar) == 12 and len(common_bulk) == 6
    right_index = {label: index for index, label in enumerate(right_labels)}
    for left_index, label in enumerate(left_labels):
        assert phi_left[:, left_index] == phi_right[:, right_index[label]]

    # The P1-bearing block of total d in each degree agrees literally on C.
    common_block_shapes = {}
    for degree in (1, 2, 3):
        k_degree = degree - 1
        fibre = symbolic_dims[k_degree]
        # Account for the P0 tensor K_degree component which precedes P1 in
        # the canonical total basis whenever it exists.
        source_offset = len(rows) * symbolic_dims[degree] if degree < 3 else 0
        left_columns = [
            source_offset + index
            for index in labelled_tensor_indices(
                left_labels, fibre, common_bulk
            )
        ]
        right_columns = [
            source_offset + index
            for index in labelled_tensor_indices(
                right_labels, fibre, common_bulk
            )
        ]
        # The target has a stationary P0 component and, from degree two on,
        # a label-bearing P1 component.  Compare it through the literal
        # common-bulk row embedding as well as the column embedding.
        stationary_rows = list(range(len(rows) * symbolic_dims[k_degree]))
        if degree >= 2:
            row_fibre = symbolic_dims[degree - 2]
            target_offset = len(stationary_rows)
            left_rows = stationary_rows + [
                target_offset + index
                for index in labelled_tensor_indices(
                    left_labels, row_fibre, common_bulk
                )
            ]
            right_rows = stationary_rows + [
                target_offset + index
                for index in labelled_tensor_indices(
                    right_labels, row_fibre, common_bulk
                )
            ]
        else:
            left_rows = right_rows = stationary_rows
        left_block = left_total[degree].extract(left_rows, left_columns)
        right_block = right_total[degree].extract(right_rows, right_columns)
        assert left_block == right_block
        common_block_shapes[degree] = left_block.shape

    r_base, r_rows, r_columns = returned_face_matrix(added, left_set)
    r_base = sparse(r_base)
    assert r_base.nnz() == 4
    r_by_degree = {
        k_degree: sparse(sp.kronecker_product(r_base, sp.eye(symbolic_dims[k_degree])))
        for k_degree in range(3)
    }
    # R is fibrewise: it neither changes Hasse order nor Koszul wedge label.
    for k_degree, matrix in r_by_degree.items():
        assert matrix.nnz() == r_base.nnz() * symbolic_dims[k_degree]
        assert matrix.shape == (
            len(r_rows) * symbolic_dims[k_degree],
            len(r_columns) * symbolic_dims[k_degree],
        )

    # The full collar and common bulk are each Spencer-forward closed.
    for subset in (collar, common_bulk):
        for label in subset:
            s, mode, order = label
            successor = (s - 1, mode, order - 1)
            if s > 0 and order > 0 and successor in right_set:
                assert successor in subset

    print(
        {
            "regular_sequence": tuple(map(str, generators)),
            "evaluation_point": (2, 4, 8),
            "hasse_jet_order": jet_order,
            "hasse_koszul_dimensions_K0_to_K2": tuple(symbolic_dims),
            "non_tangent_derivative_vectors_at_point": evaluated_derivatives,
            "production_shapes_left_right": (phi_left.shape, phi_right.shape),
            "total_dimensions_right_T3_to_T0": (
                right_total[3].cols,
                right_total[3].rows,
                right_total[2].rows,
                right_total[1].rows,
            ),
            "symbolic_d_squared_zero": True,
            "evaluation_is_chain_specialization": True,
            "P_blocks": {degree: right_total[degree].shape for degree in (1, 2, 3)},
            "C_common_bulk_labels": len(common_bulk),
            "C_literal_block_shapes": common_block_shapes,
            "R_spencer_base_shape_nnz": (r_base.shape, r_base.nnz()),
            "R_fibre_shapes": {
                degree: matrix.shape for degree, matrix in r_by_degree.items()
            },
            "collar_labels": len(collar),
            "common_bulk_spencer_forward_closed": True,
            "collar_spencer_forward_closed": True,
            "arbitrary_fixed_regular_sequence_algorithm_emitted": True,
            "integral_descent_from_localization_closed": False,
            "weighted_gram_closed": False,
            "gate_i_closed": False,
            "T4_REGULAR_SEQUENCE_PRODUCTION_HASSE_TOTALIZATION": "PASS",
        }
    )


if __name__ == "__main__":
    main()
