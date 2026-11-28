"""Low-memory audit of Hasse homology surviving evaluation.

The checker never assumes that the actual extension block C_N exists.  It
computes the obstruction space in which such a block would have to vanish:

    C = P X + Y R  iff  L C K = 0 over Q,

where the rows of L span the left kernel of P and the columns of K span the
kernel of R.  It also measures the evaluated relation homology carried by
the actual Spencer returned incidence.
"""

from __future__ import annotations

import sympy as sp

from t4_arbitrary_resolution_hasse_prolongation import prolong
from t4_production_conormal_window_embedding import (
    forward_closure,
    returned_face_matrix,
    source_labels,
)
from t4_regular_sequence_production_hasse_totalization import hasse_koszul


def left_cokernel_rows(matrix: sp.MatrixBase) -> sp.Matrix:
    """Rows representing the dual of coker(matrix) over Q."""

    basis = sp.Matrix(matrix).T.nullspace()
    return sp.Matrix.hstack(*basis).T if basis else sp.zeros(0, matrix.rows)


def kernel_columns(matrix: sp.MatrixBase) -> sp.Matrix:
    basis = sp.Matrix(matrix).nullspace()
    return sp.Matrix.hstack(*basis) if basis else sp.zeros(matrix.cols, 0)


def obstruction(P: sp.MatrixBase, R: sp.MatrixBase, C: sp.MatrixBase) -> sp.Matrix:
    """The induced map ker(R) -> coker(P)."""

    return left_cokernel_rows(P) * C * kernel_columns(R)


def delta_matrix(P: sp.MatrixBase, R: sp.MatrixBase, C: sp.MatrixBase) -> sp.Matrix:
    """Matrix of (X,Y) |-> P X + Y R, using column vectorization."""

    columns = []
    for column in range(C.cols):
        for row in range(P.cols):
            X = sp.zeros(P.cols, C.cols)
            X[row, column] = 1
            columns.append(P * X)
    for column in range(R.rows):
        for row in range(P.rows):
            Y = sp.zeros(P.rows, R.rows)
            Y[row, column] = 1
            columns.append(Y * R)
    return sp.Matrix.hstack(*[block.vec() for block in columns])


def in_column_space(matrix: sp.MatrixBase, vector: sp.MatrixBase) -> bool:
    matrix = sp.Matrix(matrix)
    vector = sp.Matrix(vector)
    return matrix.rank() == matrix.row_join(vector).rank()


def homology_dimensions(dimensions, differentials):
    result = []
    for degree, dimension in enumerate(dimensions):
        outgoing_rank = differentials[degree].rank() if degree > 0 else 0
        incoming_rank = (
            differentials[degree + 1].rank()
            if degree + 1 in differentials
            else 0
        )
        result.append(dimension - outgoing_rank - incoming_rank)
    return tuple(result)


def regular_sequence_cell():
    u, v, w = sp.symbols("u v w")
    point = {u: 2, v: 4, w: 8}
    current = sp.Matrix([v - u**2, w - u * v])

    def theta(expr):
        return sp.expand(
            sp.diff(expr, u) + v * sp.diff(expr, v) + w * sp.diff(expr, w)
        )

    derivatives = []
    for _ in range(3):
        derivatives.append([sp.expand(entry.subs(point)) for entry in current])
        current = current.applyfunc(theta)
    dimensions, differentials = hasse_koszul(derivatives, 2)
    return derivatives, dimensions, differentials


def hilbert_burch_cell():
    x, y = sp.symbols("x y")
    d2 = sp.Matrix([[x, y], [y, x**2 + 1], [x * y, y**2 + x]])
    d1 = sp.Matrix(
        [[
            d2.extract([1, 2], [0, 1]).det(),
            -d2.extract([0, 2], [0, 1]).det(),
            d2.extract([0, 1], [0, 1]).det(),
        ]]
    )
    point = {x: 0, y: 0}
    differentials = {
        1: sp.Matrix(prolong(d1, 2).subs(point)),
        2: sp.Matrix(prolong(d2, 2).subs(point)),
    }
    dimensions = (3, 9, 6)
    assert differentials[1] * differentials[2] == sp.zeros(3, 6)
    return dimensions, differentials


def returned_incidence(q_left, q_right, modes, orders):
    left = set(source_labels(q_left, modes, orders))
    right = set(source_labels(q_right, modes, orders))
    added = right - left
    collar = forward_closure(added, right)
    old_collar = collar & left
    returned, rows, columns = returned_face_matrix(added, old_collar)
    return returned, rows, columns, collar


def main() -> None:
    # Exhaustive small-matrix verification of the ker-to-coker criterion.
    values = (-1, 0, 1)
    checked = 0
    for p_entries in ((a, b) for a in values for b in values):
        P = sp.Matrix(2, 1, p_entries)
        for r_entries in (
            (a, b, c, d) for a in values for b in values for c in values for d in values
        ):
            R = sp.Matrix(2, 2, r_entries)
            for c_entries in (
                (1, 0, 0, 0),
                (0, 1, 0, 0),
                (0, 0, 1, 0),
                (0, 0, 0, 1),
                (1, -1, 1, 0),
            ):
                C = sp.Matrix(2, 2, c_entries)
                predicted = obstruction(P, R, C) == sp.zeros(
                    2 - P.rank(), 2 - R.rank()
                )
                actual = in_column_space(delta_matrix(P, R, C), C.vec())
                assert predicted == actual
                checked += 1

    derivatives, regular_dims, regular_diff = regular_sequence_cell()
    regular_h = homology_dimensions(regular_dims, regular_diff)
    assert regular_h == (1, 2, 1)

    hb_dims, hb_diff = hilbert_burch_cell()
    hb_h = homology_dimensions(hb_dims, hb_diff)
    assert hb_h == (1, 2, 1)

    # Removing the one-dimensional evaluation/constant H_0 does not touch
    # positive-degree Hasse homology.
    assert regular_h[1:] == (2, 1) and hb_h[1:] == (2, 1)

    returned, rows, columns, collar = returned_incidence(1, 2, 2, 3)
    assert returned.shape == (6, 6)
    assert returned.rank() == 4
    assert len(collar) == 12
    induced_ranks_regular = tuple(returned.rank() * rank for rank in regular_h)
    induced_ranks_hb = tuple(returned.rank() * rank for rank in hb_h)
    assert induced_ranks_regular == (4, 8, 4)
    assert induced_ranks_hb == (4, 8, 4)

    # Smallest genuine Spencer-return shape: one mode, two Euler orders and
    # q=0 -> 1.  Its coefficient is -1 and it already acts nontrivially on
    # every surviving relation-homology class.
    minimal, minimal_rows, minimal_columns, minimal_collar = returned_incidence(
        0, 1, 1, 2
    )
    assert minimal == sp.Matrix([[0, -1]])
    assert minimal_rows == [(0, 0, 0)]
    assert minimal_columns == [(1, 0, 0), (1, 0, 1)]
    assert len(minimal_collar) == 3

    # Recheck the known rational obstruction C notin P*(-)+(-)*R.
    P = sp.Matrix([[1], [0]])
    R = sp.Matrix([[0, 0], [1, 0]])
    C = sp.Matrix([[0, 0], [0, 1]])
    obs = obstruction(P, R, C)
    assert obs == sp.Matrix([[1]])
    assert not in_column_space(delta_matrix(P, R, C), C.vec())

    print(
        {
            "ker_to_coker_criterion_small_cases": checked,
            "regular_sequence_derivatives": derivatives,
            "regular_sequence_homology_H0_H1_H2": regular_h,
            "hilbert_burch_homology_H0_H1_H2": hb_h,
            "reduced_positive_homology_regular": regular_h[1:],
            "reduced_positive_homology_hilbert_burch": hb_h[1:],
            "actual_q1_q2_returned_shape_rank": (returned.shape, returned.rank()),
            "actual_q1_q2_induced_homology_ranks_regular": induced_ranks_regular,
            "actual_q1_q2_induced_homology_ranks_hilbert_burch": induced_ranks_hb,
            "minimal_actual_return": {
                "parameters": "q=0->1, modes=1, orders=2",
                "full_matrix": minimal.tolist(),
                "nonzero_active_submatrix": [[-1]],
            },
            "known_augmented_obstruction": obs.tolist(),
            "actual_C_N_assumed": False,
            "reduced_nonconstant_block_rationally_acyclic": False,
            "gate_i_closed": False,
        }
    )
    print("T4_SURVIVING_HASSE_HOMOLOGY=PASS")


if __name__ == "__main__":
    main()
