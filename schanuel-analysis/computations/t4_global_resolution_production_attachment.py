"""Low-memory checks for production attached to a global free resolution.

The example deliberately uses a non-Koszul Hilbert--Burch complex.  It checks
the typed construction Tot(Phi_q tensor J_h(F)), the relation augmentation
back to the genuine production complex, and adjacent common/returned blocks.
It does not manufacture the final T2--T4 extension coupling C_N.
"""

from __future__ import annotations

import sympy as sp

from t4_arbitrary_resolution_hasse_prolongation import prolong
from t4_production_conormal_window_embedding import (
    forward_closure,
    production_matrix,
    returned_face_matrix,
    source_labels,
    target_labels,
)


def sparse(matrix: sp.MatrixBase) -> sp.SparseMatrix:
    return sp.SparseMatrix(matrix)


def total_components(p_dims, f_dims, degree):
    return [
        (p_degree, degree - p_degree)
        for p_degree in range(2)
        if 0 <= degree - p_degree < len(f_dims)
    ]


def total_differential(phi, f_dims, f_diff, degree):
    """Differential of Tot((P1 -> P0) tensor J_h(F))."""

    p_dims = [phi.rows, phi.cols]
    source = total_components(p_dims, f_dims, degree)
    target = total_components(p_dims, f_dims, degree - 1)
    source_offsets, target_offsets = {}, {}
    offset = 0
    for component in source:
        source_offsets[component] = offset
        offset += p_dims[component[0]] * f_dims[component[1]]
    columns = offset
    offset = 0
    for component in target:
        target_offsets[component] = offset
        offset += p_dims[component[0]] * f_dims[component[1]]
    rows = offset
    result = sp.zeros(rows, columns)
    for p_degree, f_degree in source:
        column0 = source_offsets[(p_degree, f_degree)]
        width = p_dims[p_degree] * f_dims[f_degree]
        if p_degree == 1:
            block = sp.kronecker_product(phi, sp.eye(f_dims[f_degree]))
            row0 = target_offsets[(0, f_degree)]
            result[row0 : row0 + block.rows, column0 : column0 + width] += block
        if f_degree > 0:
            block = sp.kronecker_product(sp.eye(p_dims[p_degree]), f_diff[f_degree])
            row0 = target_offsets[(p_degree, f_degree - 1)]
            sign = -1 if p_degree else 1
            result[row0 : row0 + block.rows, column0 : column0 + width] += sign * block
    return sparse(result)


def tensor_indices(labels, fibre_dimension, selected):
    index = {label: position for position, label in enumerate(labels)}
    return [
        index[label] * fibre_dimension + fibre
        for label in sorted(selected)
        for fibre in range(fibre_dimension)
    ]


def main() -> None:
    x, y = sp.symbols("x y")
    point = {x: 0, y: 0}
    # A genuine three-generator Hilbert--Burch complex F2 -> F1 -> F0.
    d2 = sp.Matrix([[x, y], [y, x**2 + 1], [x * y, y**2 + x]])
    d1 = sp.Matrix([[
        d2.extract([1, 2], [0, 1]).det(),
        -d2.extract([0, 2], [0, 1]).det(),
        d2.extract([0, 1], [0, 1]).det(),
    ]])
    assert (d1 * d2).applyfunc(sp.expand) == sp.zeros(1, 2)
    assert d1.subs(point) == sp.zeros(1, 3)

    jet_order = 2
    j1, j2 = sparse(prolong(d1, jet_order)), sparse(prolong(d2, jet_order))
    assert (j1 * j2).applyfunc(sp.expand) == sp.zeros(j1.rows, j2.cols)
    f_dims = [(jet_order + 1) * rank for rank in (1, 3, 2)]
    f_diff = {1: j1, 2: j2}

    q_left, q_right = 1, 2
    labels_left = source_labels(q_left, modes=2, orders=3)
    labels_right = source_labels(q_right, modes=2, orders=3)
    rows = target_labels(q_right, ordinary_order=1, colours=1)
    phi_left = sparse(production_matrix(rows, labels_left))
    phi_right = sparse(production_matrix(rows, labels_right))
    total_left = {
        degree: total_differential(phi_left, f_dims, f_diff, degree)
        for degree in range(1, 4)
    }
    total_right = {
        degree: total_differential(phi_right, f_dims, f_diff, degree)
        for degree in range(1, 4)
    }
    for degree in (2, 3):
        assert (total_right[degree - 1] * total_right[degree]).applyfunc(sp.expand) == sp.zeros(
            total_right[degree - 1].rows, total_right[degree].cols
        )

    # The lowest-Hasse evaluation is a relation augmentation.  Tensoring it
    # gives a chain map from the total complex back to the genuine production
    # complex, rather than an ill-typed scalar augmentation of Phi itself.
    evaluated = {degree: sparse(matrix.subs(point)) for degree, matrix in total_right.items()}
    aug_f0 = sp.zeros(1, f_dims[0])
    aug_f0[0, 0] = 1
    aug_a0 = sparse(sp.kronecker_product(sp.eye(len(rows)), aug_f0))
    # Tot degree one is (P0 tensor F1) direct-sum (P1 tensor F0).
    aug_a1 = sparse(
        sp.zeros(len(labels_right), len(rows) * f_dims[1]).row_join(
            sp.kronecker_product(sp.eye(len(labels_right)), aug_f0)
        )
    )
    assert aug_a0 * evaluated[1] == phi_right * aug_a1
    assert aug_a1 * evaluated[2] == sp.zeros(len(labels_right), evaluated[2].cols)
    constant = sp.zeros(len(rows) * f_dims[0], 1)
    constant[0, 0] = 1
    assert aug_a0 * constant == sp.eye(len(rows))[:, 0]

    left_set, right_set = set(labels_left), set(labels_right)
    added = right_set - left_set
    collar = forward_closure(added, right_set)
    common = left_set - collar
    common_shapes = {}
    for degree in (1, 2, 3):
        f_degree = degree - 1
        fibre = f_dims[f_degree]
        source_offset = len(rows) * f_dims[degree] if degree < len(f_dims) else 0
        left_columns = [source_offset + i for i in tensor_indices(labels_left, fibre, common)]
        right_columns = [source_offset + i for i in tensor_indices(labels_right, fibre, common)]
        stationary = list(range(len(rows) * f_dims[f_degree]))
        if degree >= 2:
            target_offset = len(stationary)
            left_rows = stationary + [
                target_offset + i
                for i in tensor_indices(labels_left, f_dims[degree - 2], common)
            ]
            right_rows = stationary + [
                target_offset + i
                for i in tensor_indices(labels_right, f_dims[degree - 2], common)
            ]
        else:
            left_rows = right_rows = stationary
        left_block = total_left[degree].extract(left_rows, left_columns)
        right_block = total_right[degree].extract(right_rows, right_columns)
        assert left_block == right_block
        common_shapes[degree] = left_block.shape

    r_base, r_rows, r_columns = returned_face_matrix(added, left_set)
    r_base = sparse(r_base)
    returned_shapes = {}
    for f_degree, fibre in enumerate(f_dims):
        returned = sparse(sp.kronecker_product(r_base, sp.eye(fibre)))
        assert returned.nnz() == r_base.nnz() * fibre
        returned_shapes[f_degree] = returned.shape

    # A direct scalar constant-coordinate row is not an augmentation of the
    # total complex: the genuine Phi has a nonzero constant target row.
    constant_row = sp.zeros(1, len(rows))
    constant_row[0, 0] = 1
    assert constant_row * phi_right != sp.zeros(1, phi_right.cols)

    print({
        "resolution": "non-Koszul Hilbert-Burch",
        "jet_order": jet_order,
        "production_shapes": (phi_left.shape, phi_right.shape),
        "total_dimensions_T3_to_T0": (
            total_right[3].cols, total_right[3].rows,
            total_right[2].rows, total_right[1].rows,
        ),
        "square_zero": True,
        "relation_augmentation_is_chain_map_to_production": True,
        "primitive_constant_preserved": True,
        "direct_scalar_constant_augmentation_false": True,
        "common_bulk_shapes": common_shapes,
        "returned_fibre_shapes": returned_shapes,
        "actual_extension_C_N_emitted": False,
        "gate_i_closed": False,
        "T4_GLOBAL_RESOLUTION_PRODUCTION_ATTACHMENT": "PASS",
    })


if __name__ == "__main__":
    main()
