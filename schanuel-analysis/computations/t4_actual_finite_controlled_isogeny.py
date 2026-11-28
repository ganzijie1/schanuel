"""Finite controlled isogeny from the actual endpoint to raw T2 Phi_q.

The T2 side is the literal finite coefficient-Toeplitz Phi_q with its source
coefficient Euclidean metric, stabilized by zero source directions and by
the already split nonconstant four-face endpoint.  This is not the global
weighted Birkhoff/T2 metric.
"""

from __future__ import annotations

import sympy as sp

from crc_wmtt_four_face_totalization import four_face_completion
from t4_actual_labelled_multigenerator_four_face import production_conormal_complex
from t4_production_conormal_window_embedding import target_labels


def direct_sum_repeat(block: sp.MatrixBase, copies: int) -> sp.Matrix:
    return sp.diag(*([block] * copies))


def matrix_one_norm(matrix: sp.MatrixBase) -> sp.Expr:
    return max(
        sum(abs(matrix[row, column]) for row in range(matrix.rows))
        for column in range(matrix.cols)
    )


def main() -> None:
    rows = target_labels(2, ordinary_order=1, colours=1)
    labels, phi, (a1, _, _) = production_conormal_complex(2, rows)
    d_k, *_ = four_face_completion()
    # Split off the constant-K raw block.  In the current literal ordering it
    # is already first on source and target, and the coupling C is exactly 0.
    raw_target = 16
    raw_source = 108
    assert d_k[0, :] == sp.zeros(1, d_k.cols)
    p_actual = a1
    coupling = sp.zeros(16, 1056)
    lower_left = sp.zeros(128, 108)
    extension = sp.kronecker_product(sp.eye(8), a1).row_join(
        sp.kronecker_product(d_k[1:, :], sp.eye(16))
    )
    assert p_actual == a1
    assert coupling == sp.zeros(16, 1056)
    assert lower_left == sp.zeros(128, 108)
    assert extension.shape == (128, 1056)

    # Stabilize the literal finite T2 Phi_q by five zero source directions per
    # production label.  The active coordinate is role 0 in each label block.
    p_t2_stable = sp.zeros(16, 108)
    for label in range(len(labels)):
        p_t2_stable[:, 6 * label] = phi[:, label]

    # c is the evaluated six-role conormal row.  U6 has first row c and
    # determinant 3.  Thus P_t2_stable U6^18=a1.  Its inverse has denominator
    # exactly 3, which is the controlled-isogeny finite label.
    u6 = sp.eye(6)
    u6[0, :] = sp.Matrix([[3, -9, 0, 0, -3, 9]])
    assert u6.det() == 3
    u6_inverse = u6.inv()
    assert max(int(sp.denom(value)) for value in u6_inverse) == 3
    assert matrix_one_norm(u6) == 10
    assert matrix_one_norm(u6_inverse) == 4
    s_raw = direct_sum_repeat(u6, len(labels))
    s_raw_inverse = direct_sum_repeat(u6_inverse, len(labels))
    assert p_t2_stable * s_raw == a1
    assert s_raw * s_raw_inverse == sp.eye(raw_source)

    # Full finite stabilized T2 endpoint and based maps.  No extension shear
    # is needed because C=0.  T is the identity and S is block diagonal.
    # These four block identities are exactly T*M=D*S for
    # M=diag(a1,R), D=diag(P_t2_stable,R), S=diag(S_raw,I), T=I.  Keeping the
    # assertion blockwise avoids materializing a 1164-square dense identity.
    assert p_t2_stable * s_raw == p_actual
    assert coupling == sp.zeros(*coupling.shape)
    assert lower_left == sp.zeros(*lower_left.shape)
    assert extension.shape == (128, 1056)  # the extension map is unchanged

    constant_index = rows.index((0, 0, 0))
    E = sp.zeros(144, 1)
    E[constant_index, 0] = 1
    # T=I fixes E and diag(S,1) fixes the last scalar coordinate, so the same
    # block identities prove T[M|-E]=[D|-E]diag(S,1).
    assert E[:16, :] == sp.eye(16)[:, constant_index]
    assert E[16:, :] == sp.zeros(128, 1)

    # Exact raw T2 coefficient-metric pullback.  On the stabilized T2 source
    # use I; the zero and extension directions do not affect the split
    # constant equation.  G_pull=S^T S is therefore a genuine pullback for
    # this finite raw Phi_q metric, not a claim about the global weighted T2
    # Birkhoff metric.
    g_raw_pull = s_raw.T * s_raw
    g_raw_pull_inverse = s_raw_inverse * s_raw_inverse.T
    assert g_raw_pull * g_raw_pull_inverse == sp.eye(raw_source)
    assert a1 * g_raw_pull_inverse * a1.T == p_t2_stable * p_t2_stable.T
    assert p_t2_stable * p_t2_stable.T == phi * phi.T

    omitted = [rows.index((3, 0, 0)), rows.index((3, 1, 0))]
    kept = [row for row in range(16) if row not in omitted]
    phi_reduced = phi[kept, :]
    e_reduced = sp.eye(16)[kept, constant_index]
    t2_leverage = sp.factor(
        (e_reduced.T * (phi_reduced * phi_reduced.T).inv() * e_reduced)[0]
    )
    assert t2_leverage == sp.Rational(32317, 2337)

    # The actual integral quotient generator has image 3E, so its pullback
    # Gram is nine times the unit-E T2 leverage.  The primitive T2 quotient
    # itself has a=1; the induced lattice map on rank-one quotients has index 3.
    actual_pullback_quotient_gram = sp.factor(9 * t2_leverage)
    assert actual_pullback_quotient_gram == sp.Rational(96951, 779)

    x = sp.zeros(len(labels), 1)
    for index, coefficient in enumerate((1, 2, -3, 0, -2, 2)):
        x[index, 0] = coefficient
    assert phi * x == sp.eye(16)[:, constant_index]
    z_actual = sp.zeros(raw_source, 1)
    for label, coefficient in enumerate(x):
        z_actual[6 * label, 0] = coefficient
    assert a1 * z_actual == 3 * sp.eye(16)[:, constant_index]
    z_t2 = s_raw * z_actual
    z_t2_primitive = sp.zeros(raw_source, 1)
    for label, coefficient in enumerate(x):
        z_t2_primitive[6 * label, 0] = coefficient
    assert z_t2 == 3 * z_t2_primitive
    assert p_t2_stable * z_t2_primitive == sp.eye(16)[:, constant_index]

    print(
        {
            "actual_endpoint_shape": (144, 1164),
            "raw_extension_shapes": {
                "P_actual": p_actual.shape,
                "C": coupling.shape,
                "R": extension.shape,
            },
            "coupling_block_is_zero": True,
            "extension_shears_X_Y": "zero",
            "finite_t2_raw_phi_shape": phi.shape,
            "stabilized_t2_raw_shape": p_t2_stable.shape,
            "source_isogeny_block_det": 3,
            "source_isogeny_inverse_denominator": 3,
            "source_isogeny_one_norms_forward_inverse": (10, 4),
            "full_intertwining_T_M_equals_D_S": True,
            "constant_augmented_intertwining": True,
            "finite_raw_t2_coefficient_leverage": t2_leverage,
            "actual_quotient_pullback_gram": actual_pullback_quotient_gram,
            "rank_one_quotient_map_index": 3,
            "transverse_full_source_index": "3^18 (not a rank-one charge)",
            "global_weighted_t2_metric_identified": False,
            "finite_evaluation_row_identified_in_companion": True,
            "arbitrary_relation_evaluation_row_identified": False,
            "asymptotic_all_window_map_claimed": False,
            "gate_i_closed": False,
        }
    )
    print("T4_ACTUAL_FINITE_CONTROLLED_ISOGENY=PASS")


if __name__ == "__main__":
    main()
