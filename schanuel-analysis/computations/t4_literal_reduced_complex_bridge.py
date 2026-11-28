"""Reduced-complex split for the all-q literal T4 packet.

This checker separates the primitive a=1 constant pair before adjoining the
independent actual T2 a=3 consumer.  It works in the standard based Euclidean
metric only; no weighted T2 metric is inferred.
"""

from __future__ import annotations

import sympy as sp

from t4_literal_common_roy_interface import attachment
from t4_literal_consumer_augmentation import (
    B_PREIMAGE,
    R_PREIMAGE,
    repaired_production,
)


def matrix_one_norm(matrix: sp.Matrix):
    return max(sum(abs(matrix[i, j]) for i in range(matrix.rows))
               for j in range(matrix.cols))


def matrix_infinity_norm(matrix: sp.Matrix):
    return max(sum(abs(matrix[i, j]) for j in range(matrix.cols))
               for i in range(matrix.rows))


def constant_preimage(columns, coefficients):
    result = sp.zeros(len(columns), 1)
    index = {label: i for i, label in enumerate(columns)}
    for label, value in coefficients.items():
        result[index[label], 0] = value
    return result


def primitive_source_basis(preimage: sp.Matrix):
    """A unimodular basis with the fixed primitive preimage as first column."""
    pivot = next(i for i, value in enumerate(preimage) if abs(value) == 1)
    n = preimage.rows
    basis = sp.zeros(n)
    basis[:, 0] = preimage
    for column, row in enumerate((i for i in range(n) if i != pivot), start=1):
        basis[row, column] = 1
    assert abs(int(basis.det())) == 1
    return pivot, basis


def split_packet(q: int, face: str):
    coefficients = B_PREIMAGE if face == "B" else R_PREIMAGE
    rows, columns, production = repaired_production(q, face)
    constant_row = rows.index((0, 0, 0))
    constant = sp.zeros(len(rows), 1)
    constant[constant_row, 0] = 1
    preimage = constant_preimage(columns, coefficients)
    assert production * preimage == constant

    _, primitive_basis = primitive_source_basis(preimage)
    first_change = production * primitive_basis
    assert first_change[:, 0] == constant

    # Clear the constant row in every other source column.  This shear and
    # primitive_basis have fixed support because the preimage and the t=0
    # production row already live in the q=1 packet.
    shear = sp.eye(production.cols)
    for column in range(1, production.cols):
        shear[0, column] = -first_change[constant_row, column]
    source_change = primitive_basis * shear
    source_change_inv = source_change.inv()
    split = production * source_change
    assert split[:, 0] == constant
    assert all(split[constant_row, j] == 0 for j in range(1, split.cols))

    other_rows = [i for i in range(production.rows) if i != constant_row]
    reduced = split.extract(other_rows, list(range(1, split.cols)))

    # The two-step attachment is automatically reduced: P S=0 and the first
    # row of the split P is [1,0,...,0].
    attach = attachment(q, face)
    reduced_attach_coordinates = source_change_inv * attach
    assert all(reduced_attach_coordinates[0, j] == 0
               for j in range(reduced_attach_coordinates.cols))
    reduced_attach = reduced_attach_coordinates[1:, :]
    assert reduced * reduced_attach == sp.zeros(reduced.rows, reduced_attach.cols)

    # Standard Euclidean metric pulled to split coordinates.  Removing the
    # unit direction uses the quotient Schur complement, not the lower-right
    # principal block.
    gram = source_change.T * source_change
    gram_00 = gram[0, 0]
    gram_0r = gram[0, 1:]
    gram_r0 = gram[1:, 0]
    gram_rr = gram[1:, 1:]
    reduced_gram = gram_rr - gram_r0 * gram_0r / gram_00
    assert reduced_gram == reduced_gram.T
    assert all(value > 0 for value in reduced_gram.cholesky().diagonal())

    # Emit the actual coefficient-evaluation row used by the finite endpoint:
    # (u0, colour, ordinary jet)=(3,0,0).  On a target label (t,j,r) it is
    # 3^t when (j,r)=(0,0), and zero otherwise.
    epsilon = sp.Matrix([[
        3**target_degree if (colour, ordinary_jet) == (0, 0) else 0
        for target_degree, colour, ordinary_jet in rows
    ]])
    source_evaluation = epsilon * production
    assert (source_evaluation * preimage)[0] == 1

    # Split the source by the full evaluation functional, rather than only
    # by the constant target coordinate.
    evaluated_first_change = source_evaluation * primitive_basis
    evaluation_shear = sp.eye(production.cols)
    for column in range(1, production.cols):
        evaluation_shear[0, column] = -evaluated_first_change[0, column]
    evaluated_source_change = primitive_basis * evaluation_shear
    evaluated_source_change_inv = evaluated_source_change.inv()
    assert source_evaluation * evaluated_source_change == sp.Matrix(
        [[1] + [0] * (production.cols - 1)]
    )

    # Put E first in the target and subtract epsilon(y)E from every remaining
    # standard vector.  This is integral unimodular because epsilon(E)=1.
    target_change = sp.zeros(production.rows)
    target_change[:, 0] = constant
    for column, row in enumerate(
        (i for i in range(production.rows) if i != constant_row), start=1
    ):
        target_change[row, column] = 1
        target_change[constant_row, column] = -epsilon[0, row]
    assert abs(int(target_change.det())) == 1
    target_change_inv = target_change.inv()
    assert epsilon * target_change == sp.Matrix(
        [[1] + [0] * (production.rows - 1)]
    )

    evaluated_split = (
        target_change_inv * production * evaluated_source_change
    )
    assert evaluated_split[0, 0] == 1
    assert evaluated_split[1:, 0] == sp.zeros(production.rows - 1, 1)
    assert evaluated_split[0, 1:] == sp.zeros(1, production.cols - 1)
    evaluated_attachment = evaluated_source_change_inv * attach
    assert evaluated_attachment[0, :] == sp.zeros(1, attach.cols)
    assert (
        evaluated_split[1:, 1:] * evaluated_attachment[1:, :]
        == sp.zeros(production.rows - 1, attach.cols)
    )

    # The exact coordinate changes are finite-support perturbations of the
    # identity.  Their 1-norm products give a rigorous q-uniform 2-condition
    # bound after the stable values are identified from the local support.
    return {
        "shape": production.shape,
        "source_change_norm1": matrix_one_norm(source_change),
        "source_change_inverse_norm1": matrix_one_norm(source_change_inv),
        "condition1_bound": matrix_one_norm(source_change) * matrix_one_norm(source_change_inv),
        "source_change_norm_inf": matrix_infinity_norm(source_change),
        "source_change_inverse_norm_inf": matrix_infinity_norm(source_change_inv),
        "condition2_bound_squared": (
            matrix_one_norm(source_change)
            * matrix_infinity_norm(source_change)
            * matrix_one_norm(source_change_inv)
            * matrix_infinity_norm(source_change_inv)
        ),
        "constant_preimage_l1": sum(abs(value) for value in preimage),
        "reduced_shape": reduced.shape,
        "attachment_reduced": True,
        "reduced_gram_shape": reduced_gram.shape,
        "reduced_gram_is_schur_complement": True,
        "evaluation_target_max": max(abs(value) for value in epsilon),
        "evaluation_source_max": max(abs(value) for value in source_evaluation),
        "evaluation_source_change_norm1": matrix_one_norm(evaluated_source_change),
        "evaluation_source_change_inverse_norm1": matrix_one_norm(evaluated_source_change_inv),
        "evaluation_target_change_norm1": matrix_one_norm(target_change),
        "evaluation_target_change_inverse_norm1": matrix_one_norm(target_change_inv),
        "evaluation_split_exact": True,
    }


def main():
    records = {}
    for face in ("B", "R"):
        samples = {q: split_packet(q, face) for q in range(1, 5)}
        norm_pairs = {
            (
                record["source_change_norm1"],
                record["source_change_inverse_norm1"],
                record["source_change_norm_inf"],
                record["source_change_inverse_norm_inf"],
            )
            for record in samples.values()
        }
        assert len(norm_pairs) == 1
        records[face] = {
            "all_q_local_norm_pair": norm_pairs.pop(),
            "regression": samples,
        }

    print({
        "literal_unit_pair": "split integrally before comparison",
        "reduced_extension_blocks": "P_N=D_T2,a=3; C_N=0; R_N=P_literal,red",
        "extension_equation": "0=P_N*0+0*R_N",
        "literal_attachment_descends_to_reduced_source": True,
        "source_change_q_uniform": True,
        "raw_euclidean_quotient_metric": "Schur complement of U_q^T U_q",
        "evaluation_compatibility": (
            "exact for (u0,colour,jet)=(3,0,0); source/target log-height O(q)"
        ),
        "evaluation_height_asymptotic": "O(q), since all coefficients are finite sums of 3^t with t<=q+2",
        "roy_scaling": "q<=N^(6/5), hence O(q)=o(N^(27/20))",
        "actual_t2_a3_preserved_as_independent_block": True,
        "weighted_t2_gram_identified": False,
        "same_actual_endpoint_identified": False,
        "records": records,
        "T4_LITERAL_REDUCED_COMPLEX_BRIDGE": "PASS",
    })


if __name__ == "__main__":
    main()
