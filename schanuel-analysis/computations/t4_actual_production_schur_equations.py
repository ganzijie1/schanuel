"""Exact Schur-equation audit for adjacent production B/R windows.

This file only studies the displayed two-term coefficient-Toeplitz map.  It
does not manufacture, or make a claim about, the missing signed four-face
complex.  Row-Hermite lifts are used to compute exact least common
denominators; Smith factors record the small integral lattices.
"""

from __future__ import annotations

from itertools import combinations
from math import lcm

import sympy as sp
from flint import fmpz_mat
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


def to_flint(matrix: sp.MatrixBase) -> fmpz_mat:
    return fmpz_mat(
        matrix.rows, matrix.cols, [int(value) for value in matrix]
    )


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[index, index]))
        for index in range(min(normal.shape))
        if normal[index, index]
    )


def row_hnf_lift(
    old: sp.MatrixBase, tail: sp.MatrixBase
) -> tuple[sp.Matrix, int, sp.Rational] | None:
    """Return a canonical HNF lift Y with tail=Y*old.

    The common denominator is minimal.  Indeed the nonzero rows of the row
    HNF are a basis of row_Z(old), so the unique coefficients of each tail
    row in that basis have denominator equal to the order of its class in
    row_Q(old)/row_Z(old).  The reported norm is the exact maximum row l1 norm
    of this canonical lift; no minimum-norm assertion is made.
    """

    hnf_f, transform_f = to_flint(sp.Matrix(old)).hnf(transform=True)
    hnf = sp.Matrix(hnf_f.tolist())
    transform = sp.Matrix(transform_f.tolist())
    nonzero = [
        row
        for row in range(hnf.rows)
        if any(hnf[row, column] for column in range(hnf.cols))
    ]
    basis = hnf[nonzero, :]
    basis_transform = transform[nonzero, :]
    pivot_columns = list(basis.rref()[1][: basis.rows])
    square = basis[:, pivot_columns]

    lifts: list[sp.Matrix] = []
    denominator = 1
    for row in range(tail.rows):
        coefficients = square.T.inv() * tail[row, pivot_columns].T
        if coefficients.T * basis != tail[row, :]:
            return None
        lift = coefficients.T * basis_transform
        lifts.append(lift)
        for value in lift:
            denominator = lcm(denominator, int(sp.denom(value)))

    result = sp.Matrix.vstack(*lifts) if lifts else sp.zeros(0, old.rows)
    assert result * old == tail
    norm = max(
        (sum(abs(value) for value in result.row(row)) for row in range(result.rows)),
        default=sp.Integer(0),
    )
    return result, denominator, sp.Rational(norm)


def rational_defect_decomposition(
    old: sp.MatrixBase, tail: sp.MatrixBase
) -> tuple[list[int], sp.Matrix, int, sp.Rational]:
    """Write tail=coefficients*[old; defect] with a minimal Q-complement.

    The defect rows are greedily selected literal tail rows.  Their number is
    the rational rank jump.  The returned denominator and norm refer to the
    canonical solve in an RREF-selected row basis; no integral or minimum-norm
    claim is made.
    """

    current = sp.Matrix(old)
    current_rank = current.rank()
    defect_indices: list[int] = []
    for index in range(tail.rows):
        candidate = current.col_join(tail[index, :])
        candidate_rank = candidate.rank()
        if candidate_rank > current_rank:
            defect_indices.append(index)
            current = candidate
            current_rank = candidate_rank

    augmented = sp.Matrix(old).col_join(tail[defect_indices, :])
    row_basis_indices = list(augmented.T.rref()[1])
    row_basis = augmented[row_basis_indices, :]
    pivot_columns = list(row_basis.rref()[1])
    square = row_basis[:, pivot_columns]
    assert square.rows == square.cols

    coefficients = sp.zeros(tail.rows, augmented.rows)
    denominator = 1
    for index in range(tail.rows):
        basis_coefficients = square.T.inv() * tail[index, pivot_columns].T
        assert basis_coefficients.T * row_basis == tail[index, :]
        for basis_index, augmented_index in enumerate(row_basis_indices):
            value = basis_coefficients[basis_index]
            coefficients[index, augmented_index] = value
            denominator = lcm(denominator, int(sp.denom(value)))

    assert coefficients * augmented == tail
    norm = max(
        (
            sum(abs(value) for value in coefficients.row(index))
            for index in range(coefficients.rows)
        ),
        default=sp.Integer(0),
    )
    return defect_indices, coefficients, denominator, sp.Rational(norm)


def best_literal_defect_decomposition(
    old: sp.MatrixBase, tail: sp.MatrixBase
) -> tuple[list[int], sp.Matrix, int, sp.Rational, int]:
    """Optimize over all literal tail-row bases of the rational defect."""

    kernel = sp.Matrix.hstack(*sp.Matrix(old).nullspace())
    quotient = sp.Matrix(tail) * kernel
    defect_rank = quotient.rank()
    assert defect_rank == old.col_join(tail).rank() - old.rank()

    best = None
    admissible = 0
    for selected in combinations(range(tail.rows), defect_rank):
        quotient_basis = quotient[list(selected), :]
        if quotient_basis.det() == 0:
            continue
        admissible += 1
        augmented = sp.Matrix(old).col_join(tail[list(selected), :])
        lift = row_hnf_lift(augmented, tail)
        assert lift is not None
        coefficients, denominator, norm = lift
        score = (denominator, sp.Rational(norm), selected)
        if best is None or score < best[0]:
            best = (score, list(selected), coefficients)

    assert best is not None
    score, selected, coefficients = best
    augmented = sp.Matrix(old).col_join(tail[selected, :])
    assert coefficients * augmented == tail
    return selected, coefficients, score[0], score[1], admissible


def adjacent_blocks(
    q: int,
    modes: int,
    orders: int,
    ordinary_order: int,
    colours: int,
    direction: str,
    synchronized_source: bool = False,
):
    old_rows = target_labels(q, ordinary_order, colours)
    old_columns = source_labels(q, modes, orders)
    if direction == "B":
        new_rows = target_labels(q, ordinary_order, colours + 1)
        new_columns = source_labels(
            q, modes + int(synchronized_source), orders
        )
    elif direction == "R":
        new_rows = target_labels(q, ordinary_order + 1, colours)
        new_columns = source_labels(
            q, modes, orders + int(synchronized_source)
        )
    else:
        raise ValueError(direction)

    old_row_set = set(old_rows)
    old_column_set = set(old_columns)
    tail_rows = [label for label in new_rows if label not in old_row_set]
    tail_columns = [label for label in new_columns if label not in old_column_set]
    a = production_matrix(old_rows, old_columns)
    b = production_matrix(tail_rows, old_columns)
    c = (
        production_matrix(old_rows, tail_columns)
        if tail_columns
        else sp.zeros(len(old_rows), 0)
    )
    d = (
        production_matrix(tail_rows, tail_columns)
        if tail_columns
        else sp.zeros(len(tail_rows), 0)
    )
    return old_rows, tail_rows, old_columns, tail_columns, a, b, c, d


def annihilator_coefficients(nodes: list[int], multiplicity: int) -> list[int]:
    x = sp.symbols("x")
    polynomial = sp.Poly(
        sp.prod((x - node) ** multiplicity for node in nodes), x
    )
    return [int(value) for value in polynomial.all_coeffs()]


def colour_recurrence_y(q, modes, orders, ordinary_order, colours):
    """Integral B-face recurrence, valid once colours >= modes*orders-1."""

    rows, tail, _, _, a, b, _, _ = adjacent_blocks(
        q, modes, orders, ordinary_order, colours, "B"
    )
    degree = modes * orders
    assert colours >= degree - 1
    coefficients = annihilator_coefficients(
        [2**mode for mode in range(modes)], orders
    )
    row_index = {label: index for index, label in enumerate(rows)}
    y = sp.zeros(len(tail), len(rows))
    for tail_index, (t, new_colour, jet) in enumerate(tail):
        for lag in range(1, degree + 1):
            old_label = (t, new_colour - lag, jet)
            y[tail_index, row_index[old_label]] = -coefficients[lag]
    assert y * a == b
    return rows, tail, a, b, y, coefficients


def jet_recurrence_y(q, modes, orders, ordinary_order, colours):
    """Integral R-face recurrence, valid once R >= modes*orders-1."""

    rows, tail, _, _, a, b, _, _ = adjacent_blocks(
        q, modes, orders, ordinary_order, colours, "R"
    )
    degree = modes * orders
    assert ordinary_order >= degree - 1
    coefficients = annihilator_coefficients(list(range(modes)), orders)
    row_index = {label: index for index, label in enumerate(rows)}
    y = sp.zeros(len(tail), len(rows))
    for tail_index, (t, colour, jet) in enumerate(tail):
        # The additional top-t rows with jet <= R are structural zero rows.
        if jet <= ordinary_order:
            assert b[tail_index, :] == sp.zeros(1, b.cols)
            continue
        for lag in range(1, degree + 1):
            if t < lag:
                continue
            old_label = (t - lag, colour, jet - lag)
            y[tail_index, row_index[old_label]] = -coefficients[lag]
    assert y * a == b
    return rows, tail, a, b, y, coefficients


def main() -> None:
    # The actual finite endpoint underlying the constant-line Z/3 consumer.
    actual = {}
    for direction in ("B", "R"):
        blocks = adjacent_blocks(2, 2, 3, 1, 1, direction)
        old_rows, tail_rows, _, _, a, b, _, _ = blocks
        assert a.shape == (16, 18) and a.rank() == 14
        assert a.col_join(b).rank() == 18
        assert row_hnf_lift(a, b) is None
        defect_indices, defect_lift, defect_denominator, defect_norm = (
            rational_defect_decomposition(a, b)
        )
        assert len(defect_indices) == 4
        (
            best_defect_indices,
            best_defect_lift,
            best_defect_denominator,
            best_defect_norm,
            admissible_defect_bases,
        ) = best_literal_defect_decomposition(a, b)
        assert best_defect_lift * a.col_join(b[best_defect_indices, :]) == b
        actual[direction] = {
            "tail_rows": len(tail_rows),
            "rank_A": a.rank(),
            "rank_A_stack_B": a.col_join(b).rank(),
            "snf_A": smith_factors(a),
            "snf_A_stack_B": smith_factors(a.col_join(b)),
            "rational_Y_exists": False,
            "defect_rank": len(defect_indices),
            "defect_labels": [tail_rows[index] for index in defect_indices],
            "augmented_decomposition_denominator": defect_denominator,
            "augmented_decomposition_l1_norm": defect_norm,
            "admissible_literal_defect_bases": admissible_defect_bases,
            "best_defect_labels": [
                tail_rows[index] for index in best_defect_indices
            ],
            "best_decomposition_denominator": best_defect_denominator,
            "best_decomposition_l1_norm": best_defect_norm,
        }

    # If the dual source cutoff is enlarged at the same time, form all four
    # blocks.  C=A*Z is integral in these two actual samples, but B=Y*A still
    # fails over Q, so there is no Schur diagonalization.
    synchronized = {}
    for direction in ("B", "R"):
        _, _, _, _, a, b, c, d = adjacent_blocks(
            2, 2, 3, 1, 1, direction, synchronized_source=True
        )
        z_lift = row_hnf_lift(a.T, c.T)
        assert z_lift is not None and z_lift[1] == 1
        z = z_lift[0].T
        assert a * z == c
        assert row_hnf_lift(a, b) is None
        synchronized[direction] = {
            "block_shapes": (a.shape, b.shape, c.shape, d.shape),
            "rational_Y_exists": False,
            "integral_Z_exists": True,
            "canonical_Z_l1_norm": z_lift[2],
        }

    # A saturated mixed sample: rational Schur equations exist, but their
    # exact least common denominators have extra 2-primary content.  The
    # current actual constant-line BIR consumer has exponent 3, so neither 6
    # nor 24 can be silently charged to that same consumer.
    denominator_witnesses = {}
    for direction, expected in (("B", 6), ("R", 24)):
        _, _, _, _, a, b, _, _ = adjacent_blocks(1, 3, 3, 1, 3, direction)
        lift = row_hnf_lift(a, b)
        assert lift is not None and lift[1] == expected
        denominator_witnesses[direction] = {
            "shape_A": a.shape,
            "rank_A": a.rank(),
            "snf_A": smith_factors(a),
            "snf_A_stack_B": smith_factors(a.col_join(b)),
            "minimum_common_denominator": lift[1],
            "canonical_HNF_lift_l1_norm": lift[2],
            "divides_actual_BIR_index_3": 3 % lift[1] == 0,
        }

    # Stable recurrences give exact integral shears, but only beyond the
    # order n=M*E.  Their coefficient heights are explicit.
    rows_b, _, _, _, y_b, coefficients_b = colour_recurrence_y(1, 2, 2, 1, 3)
    rows_r, tail_r, _, _, y_r, coefficients_r = jet_recurrence_y(1, 2, 2, 3, 1)
    norm_b = max(sum(abs(value) for value in y_b.row(i)) for i in range(y_b.rows))
    norm_r = max(sum(abs(value) for value in y_r.row(i)) for i in range(y_r.rows))
    assert norm_b == (sp.prod(1 + 2**mode for mode in range(2)) ** 2 - 1)
    assert norm_r == sp.factorial(2) ** 2 - 1

    constant_index_b = rows_b.index((0, 0, 0))
    constant_index_r = rows_r.index((0, 0, 0))
    assert max(abs(value) for value in y_b[:, constant_index_b]) == 4
    assert y_r[:, constant_index_r] == sp.zeros(len(tail_r), 1)

    # Evaluation at (u0,j0,r0)=(3,0,0) is compatible with the row shear.
    # In B growth it has no tail support.  In R growth its only tail entry is
    # a structural zero top-t row, whose row in Y is zero.
    assert all(label[1:] != (0, 0) for label in adjacent_blocks(1, 2, 2, 1, 3, "B")[1])
    r_tail = adjacent_blocks(1, 2, 2, 3, 1, "R")[1]
    evaluation_tail_support = [i for i, label in enumerate(r_tail) if label[1:] == (0, 0)]
    assert evaluation_tail_support
    assert all(y_r[i, :] == sp.zeros(1, y_r.cols) for i in evaluation_tail_support)

    print(
        {
            "actual_endpoint": actual,
            "synchronized_four_blocks": synchronized,
            "denominator_witnesses": denominator_witnesses,
            "stable_colour_recurrence": {
                "threshold": "B>=M*E-1",
                "coefficients_sample": coefficients_b,
                "sample_l1_norm": norm_b,
                "general_l1_norm": "prod_m(1+2^m)^E-1",
            },
            "stable_jet_recurrence": {
                "threshold": "R>=M*E-1",
                "coefficients_sample": coefficients_r,
                "sample_l1_norm": norm_r,
                "general_l1_norm": "(M!)^E-1",
            },
            "constant_evaluation_transport_checked": True,
            "same_BIR_index_3_absorbs_denominators": False,
            "complete_four_face_complex_claimed": False,
            "gate_i_closed": False,
        }
    )
    print("T4_ACTUAL_PRODUCTION_SCHUR_EQUATIONS=PASS")


if __name__ == "__main__":
    main()
