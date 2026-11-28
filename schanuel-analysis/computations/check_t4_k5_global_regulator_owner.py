"""Exact algebraic checks for the K5 global-regulator owner audit."""

from __future__ import annotations

import sympy as sp


def borel_rank_over_q(weight: int) -> int:
    """Rank of K_(2*weight-1)(Q), for weight >= 2."""
    assert weight >= 2
    return 1 if weight % 2 == 1 else 0


def finite_field_k_rank(degree: int) -> int:
    """Free rank in Quillen's finite-field K-groups."""
    assert degree > 0
    return 0


def main() -> None:
    # The first two relevant Borel ranks over Q.
    assert borel_rank_over_q(2) == 0  # K3
    assert borel_rank_over_q(3) == 1  # K5

    # The localization target K4(F2)+K4(F3) has no free part (indeed is zero).
    localization_residue_rank = (
        finite_field_k_rank(4) + finite_field_k_rank(4)
    )
    assert localization_residue_rank == 0

    # S-unit exponents in the basis (2,3).
    exponent_x = sp.Matrix([0, -1])       # x=1/3
    exponent_one_minus_x = sp.Matrix([1, -1])  # 1-x=2/3
    boundary_matrix = sp.Matrix.hstack(exponent_x, exponent_one_minus_x)
    assert boundary_matrix.det() == 1

    # The next weight-three differential repeats x, so the three-fold wedge
    # vanishes, although the first boundary {x}_2 tensor x is nonzero.
    exponent_triple = sp.Matrix.hstack(
        exponent_x, exponent_one_minus_x, exponent_x
    )
    assert exponent_triple.rank() == 2
    first_trilog_boundary_nonzero = boundary_matrix.det() != 0
    assert first_trilog_boundary_nonzero

    # A direct-sum regulator adds a third coordinate but acts as I_2 on the
    # retained logarithm plane.
    r = sp.symbols("r", nonzero=True, real=True)
    direct_sum = sp.diag(1, 1, r)
    label_restriction = direct_sum[:2, :2]
    assert label_restriction.T * label_restriction == sp.eye(2)

    # Multiplying both label rows by one scalar owner is a repeated
    # measurement.  Raw Gram and exact squared support cost coincide.
    scalar_stack = sp.Matrix.vstack(sp.eye(2), r * sp.eye(2))
    gram = sp.simplify(scalar_stack.T * scalar_stack)
    support_cost_squared = 1 + r**2
    assert gram == support_cost_squared * sp.eye(2)
    normalized_gram = sp.simplify(gram / support_cost_squared)
    assert normalized_gram == sp.eye(2)

    print("T4_K5_GLOBAL_REGULATOR_OWNER: PASS")
    print("K5_Q_RATIONAL_RANK=1")
    print("K5_Z_ONE_SIXTH_EXTRA_RATIONAL_RANK=0")
    print("ONE_THIRD_TRILOG_BOUNDARY_DETERMINANT=1")
    print("ONE_THIRD_TRILOG_IS_CLOSED_K5_CLASS=FALSE")
    print("DIRECT_SUM_TWO_LOG_GAIN=1")
    print("SCALAR_TENSOR_SUPPORT_NORMALIZED_GAIN=1")
    print("REAL_PADIC_STRICT_SURPLUS=NOT_CONSTRUCTED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
