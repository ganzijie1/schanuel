"""Exact tangent audit of the full quadratic-gauge rank-one frontier."""

from __future__ import annotations

import pickle
from pathlib import Path

import sympy as sp


CACHE = Path(__file__).with_name("t2_joint_third_shear_coeff_cache.pkl")


def vector(matrix: sp.Matrix) -> list[sp.Expr]:
    return list(matrix)


def coefficient_at_infinity(
    matrix: sp.Matrix, e: sp.Symbol, order: int
) -> sp.Matrix:
    return matrix.applyfunc(
        lambda entry: sp.limit(entry / e**order, e, sp.oo)
    )


def main() -> None:
    with CACHE.open("rb") as source:
        data = pickle.load(source)
    a, c, d, f = (data[key] for key in ("A1p", "A0p", "Am1p", "Am2p"))
    y1, y2, h0, h1 = (
        data[key] for key in ("Y1quad", "Y2quad", "H0quad", "H1quad")
    )

    e = sp.symbols("e", positive=True)
    gauge = sp.eye(10) + e * y1 + e**2 * y2
    inverse = gauge.inv(method="DM")
    ell = coefficient_at_infinity(inverse, e, 1)
    remainder = (inverse - e * ell).applyfunc(sp.cancel)
    m = coefficient_at_infinity(remainder, e, 0)
    remainder = (remainder - m).applyfunc(sp.cancel)
    n = coefficient_at_infinity(e * remainder, e, 0)
    remainder = (remainder - e**-1 * n).applyfunc(sp.cancel)
    p = coefficient_at_infinity(e**2 * remainder, e, 0)
    assert ell.rank() == 1

    # The four leading left-inverse recurrences certify the extracted jet.
    zero = sp.zeros(10)
    assert y2 * ell == zero
    assert y2 * m + y1 * ell == zero
    assert y2 * n + y1 * m + ell == zero
    assert y2 * p + y1 * n + m == sp.eye(10)

    dy1_vars = sp.symbols("x0:100")
    dy2_vars = sp.symbols("u0:100")
    dh0_vars = sp.symbols("v0:100")
    dh1_vars = sp.symbols("w0:100")
    variables = dy1_vars + dy2_vars + dh0_vars + dh1_vars
    dy1 = sp.Matrix(10, 10, dy1_vars)
    dy2 = sp.Matrix(10, 10, dy2_vars)
    dh0 = sp.Matrix(10, 10, dh0_vars)
    dh1 = sp.Matrix(10, 10, dh1_vars)

    top_matrix, top_rhs = sp.linear_eq_to_matrix(
        vector(a * dy2) + vector(a * a * dy1 + a * c * dy2),
        dy1_vars + dy2_vars,
    )
    assert all(entry == 0 for entry in top_rhs)
    assert top_matrix.to_DM().rank() == 60

    # Linearization of the exact e^3, e^2 and e^1 intertwining equations.
    high_tangent = (
        vector(a * dy2)
        + vector(a * dy1 + c * dy2 - dy2 * h0 - y2 * dh0)
        + vector(
            c * dy1 + d * dy2
            - (dy1 - 4 * dy2) * h0
            - (y1 - 4 * y2) * dh0
            - dy2 * h1 - y2 * dh1
        )
    )

    # The derivative -G^-1(delta G)G^-1 must have no e^4,e^3,e^2 terms.
    inverse_stratum = (
        vector(ell * dy2 * ell)
        + vector(
            ell * dy2 * m + m * dy2 * ell + ell * dy1 * ell
        )
        + vector(
            ell * dy2 * n + m * dy2 * m + n * dy2 * ell
            + ell * dy1 * m + m * dy1 * ell
        )
    )
    tangent_matrix, tangent_rhs = sp.linear_eq_to_matrix(
        high_tangent + inverse_stratum, variables
    )
    assert all(entry == 0 for entry in tangent_rhs)
    tangent_rank = tangent_matrix.to_DM().rank()
    tangent_target_fiber_dimension = 200 - tangent_matrix[:, 200:].to_DM().rank()
    gauge_tangent_dimension = (
        len(variables) - tangent_rank - tangent_target_fiber_dimension
    )

    delta_ell = -(
        ell * dy2 * p + m * dy2 * n + n * dy2 * m + p * dy2 * ell
        + ell * dy1 * n + m * dy1 * m + n * dy1 * ell
    )
    shift_linear = y1 - 4 * y2
    shift_constant = sp.eye(10) - 2 * y1 + 4 * y2
    residual = c + d * y1 + f * y2 - shift_linear * h1 - shift_constant * h0
    obstruction = ell * residual
    assert obstruction.rank() == 1 and obstruction != zero
    delta_residual = (
        d * dy1 + f * dy2
        - (dy1 - 4 * dy2) * h1 - shift_linear * dh1
        + (2 * dy1 - 4 * dy2) * h0 - shift_constant * dh0
    )
    delta_obstruction = delta_ell * residual + ell * delta_residual

    jacobian, jacobian_rhs = sp.linear_eq_to_matrix(
        vector(delta_obstruction), variables
    )
    assert all(entry == 0 for entry in jacobian_rhs)
    combined = tangent_matrix.col_join(jacobian)
    combined_rank = combined.to_DM().rank()
    kernel_target_fiber_dimension = 200 - combined[:, 200:].to_DM().rank()
    kernel_gauge_projection_dimension = (
        len(variables) - combined_rank - kernel_target_fiber_dimension
    )

    # First-order Newton correction: delta(LR0)=-LR0 while remaining tangent
    # to both the three-layer family and the inverse-order-one stratum.
    obstruction_vector = sp.Matrix(100, 1, vector(obstruction))
    newton_rhs = sp.zeros(tangent_matrix.rows, 1).col_join(-obstruction_vector)
    newton_augmented_rank = combined.row_join(newton_rhs).to_DM().rank()

    print({
        "ambient_variation_dimension": len(variables),
        "highest_layer_gauge_nullity": 200 - top_matrix.to_DM().rank(),
        "three_layer_plus_inverse_stratum_rank": tangent_rank,
        "admissible_tangent_dimension": len(variables) - tangent_rank,
        "admissible_gauge_projection_dimension": gauge_tangent_dimension,
        "admissible_target_fiber_dimension": tangent_target_fiber_dimension,
        "obstruction_jacobian_rank_mod_tangent": combined_rank - tangent_rank,
        "homogeneous_obstruction_kernel_dimension": (
            len(variables) - combined_rank
        ),
        "homogeneous_obstruction_gauge_projection_dimension": (
            kernel_gauge_projection_dimension
        ),
        "homogeneous_obstruction_target_fiber_dimension": (
            kernel_target_fiber_dimension
        ),
        "newton_coefficient_augmented_ranks": (
            combined_rank, newton_augmented_rank
        ),
        "first_order_newton_correction_exists": (
            combined_rank == newton_augmented_rank
        ),
        "current_obstruction_rank": obstruction.rank(),
        "exact_quadratic_solution_claim": False,
        "weighted_or_sectorial_gate_closed": False,
    })


if __name__ == "__main__":
    main()
