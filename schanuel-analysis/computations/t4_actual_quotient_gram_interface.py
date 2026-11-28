"""Exact quotient Gram and minimal metric interface for the actual endpoint.

The Euclidean calculation is a finite prototype in the displayed source
basis.  It is deliberately not identified with the weighted T2 metric.
"""

from __future__ import annotations

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_labelled_multigenerator_four_face import production_conormal_complex
from t4_production_conormal_window_embedding import target_labels


def smith_factors(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def main() -> None:
    rows = target_labels(2, ordinary_order=1, colours=1)
    labels, phi, (a1, _, _) = production_conormal_complex(2, rows)
    d_k, *_ = four_face_completion()
    constant_index = rows.index((0, 0, 0))

    # Literal endpoint block form.  The four-face Gram is diagonal: the
    # constant K row has no face source and every other K row has one unit
    # source.  Hence the constant leverage reduces exactly to a1.
    endpoint = sp.kronecker_product(sp.eye(9), a1).row_join(
        sp.kronecker_product(d_k, sp.eye(16))
    )
    assert endpoint.shape == (144, 1164)
    assert d_k * d_k.T == sp.diag(0, *([1] * 8))
    endpoint_gram = endpoint * endpoint.T
    expected_gram = sp.kronecker_product(sp.eye(9), a1 * a1.T) + sp.kronecker_product(
        d_k * d_k.T, sp.eye(16)
    )
    assert endpoint_gram == expected_gram

    e = sp.eye(16)[:, constant_index]
    E = sp.zeros(144, 1)
    E[constant_index, 0] = 1

    # Remove exactly the two zero/free target rows to obtain a full-row-rank
    # presentation of the same image.  This computes the Moore-Penrose
    # leverage without forming a 144 x 144 pseudoinverse.
    omitted = [rows.index((3, 0, 0)), rows.index((3, 1, 0))]
    kept = [row for row in range(16) if row not in omitted]
    phi_reduced = phi[kept, :]
    a1_reduced = a1[kept, :]
    e_reduced = e[kept, :]
    assert phi_reduced.rank() == a1_reduced.rank() == 14

    # The six conormal coefficients are (3,-9,0,0,-3,9), whose squared norm
    # is 180.  Thus a1*a1^T=180*phi*phi^T exactly.
    assert a1 * a1.T == 180 * phi * phi.T
    phi_leverage = sp.factor(
        (e_reduced.T * (phi_reduced * phi_reduced.T).inv() * e_reduced)[0]
    )
    leverage = sp.factor(
        (e_reduced.T * (a1_reduced * a1_reduced.T).inv() * e_reduced)[0]
    )
    assert phi_leverage == sp.Rational(32317, 2337)
    assert leverage == sp.Rational(32317, 420660)
    assert phi_leverage == 180 * leverage

    minimum_source = a1_reduced.T * (a1_reduced * a1_reduced.T).inv() * e_reduced
    assert a1 * minimum_source == e
    assert sp.factor((minimum_source.T * minimum_source)[0]) == leverage
    full_minimum_source = sp.zeros(endpoint.cols, 1)
    full_minimum_source[: a1.cols, 0] = minimum_source
    assert endpoint * full_minimum_source == E
    assert sp.factor((full_minimum_source.T * full_minimum_source)[0]) == leverage

    # The oriented integral quotient generator maps to 3E.  Therefore its
    # one-dimensional quotient Gram/covolume squared is 3^2 times leverage.
    quotient_gram = sp.factor(9 * leverage)
    assert quotient_gram == sp.Rational(32317, 46740)

    # Minimal constant augmentation: ker[M|-E] records Mx=nE.  Modulo
    # ker(M) x {0}, it is the rank-one CommonRoyCertificate quotient.
    augmented = endpoint.row_join(-E)
    assert augmented.shape == (144, 1165)
    x = sp.zeros(len(labels), 1)
    for index, coefficient in enumerate((1, 2, -3, 0, -2, 2)):
        x[index, 0] = coefficient
    assert phi * x == e
    z = sp.zeros(endpoint.cols, 1)
    for label_index, coefficient in enumerate(x):
        z[6 * label_index, 0] = coefficient
    augmented_generator = z.col_join(sp.Matrix([3]))
    assert augmented * augmented_generator == sp.zeros(144, 1)

    # The same visible 128-unit block reduces the augmented Smith calculation
    # to [a1|-e].  Adding the constant column kills exactly one factor 3.
    small_augmented = a1.row_join(-e)
    assert smith_factors(small_augmented) == [1] + [3] * 12 + [6]
    derived_full_augmented_factors = [1] * 128 + smith_factors(small_augmented)
    assert derived_full_augmented_factors == [1] * 129 + [3] * 12 + [6]
    assert augmented.cols - len(derived_full_augmented_factors) == 1023
    assert endpoint.cols - 142 == 1022

    # Strict metric non-identifiability: changing only the positive source
    # Gram on the constant A1 source block from I to 2I doubles the leverage,
    # while M, E, Smith factors and the integral quotient remain unchanged.
    weighted_operator = a1_reduced * (sp.eye(a1_reduced.cols) / 2) * a1_reduced.T
    leverage_weight_2 = sp.factor(
        (e_reduced.T * weighted_operator.inv() * e_reduced)[0]
    )
    assert leverage_weight_2 == 2 * leverage

    print(
        {
            "actual_endpoint_shape": endpoint.shape,
            "minimal_constant_augmented_shape": augmented.shape,
            "augmented_kernel_rank": 1023,
            "kernel_rank_before_augmentation": 1022,
            "quotient_rank": 1,
            "visible_unit_schur_rank": 128,
            "constant_schur_block_shape": a1.shape,
            "standard_euclidean_constant_leverage": leverage,
            "standard_euclidean_quotient_gram": quotient_gram,
            "augmented_smith_factors": "1^129,3^12,6",
            "explicit_augmented_kernel_generator": True,
            "metric_weight_2_leverage": leverage_weight_2,
            "same_integral_data_different_metric": True,
            "finite_raw_t2_pullback_map_in_separate_checker": True,
            "global_weighted_t2_pullback_map_supplied": False,
            "prototype_euclidean_gram_is_t2_metric": False,
            "gate_i_closed": False,
        }
    )
    print("T4_ACTUAL_QUOTIENT_GRAM_INTERFACE=PASS")


if __name__ == "__main__":
    main()
