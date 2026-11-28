"""Low-memory intertwining audit for single- and two-coefficient T2 gauges."""

from __future__ import annotations

import pickle
from pathlib import Path

import sympy as sp


CACHE = Path(__file__).with_name("t2_joint_third_shear_coeff_cache.pkl")


def main() -> None:
    with CACHE.open("rb") as source:
        data = pickle.load(source)
    a, c, d = data["A1p"], data["A0p"], data["Am1p"]

    # If B(e)(I+eY)=(I+(e-2)Y)H(e) with H=O(1), comparison of
    # e^2 and e^1 gives AY=0 and A+CY=YH0.  Applying A eliminates H0.
    variables = sp.symbols("y0:100")
    y = sp.Matrix(10, 10, variables)
    equations = list(a * y) + list(a * c * y + a * a)
    coefficient, rhs = sp.linear_eq_to_matrix(equations, variables)
    single_rank = coefficient.to_DM().rank()
    single_augmented_rank = coefficient.row_join(rhs).to_DM().rank()
    assert (single_rank, single_augmented_rank) == (50, 51)

    # For G=I+eY1+e^2Y2 the top necessary equations are homogeneous:
    # AY2=0 and A^2Y1+ACY2=0.
    u = sp.symbols("u0:100")
    v = sp.symbols("v0:100")
    y1 = sp.Matrix(10, 10, u)
    y2 = sp.Matrix(10, 10, v)
    top_equations = list(a * y2) + list(a * a * y1 + a * c * y2)
    top_matrix, top_rhs = sp.linear_eq_to_matrix(top_equations, u + v)
    top_rank = top_matrix.to_DM().rank()
    assert top_rank == 60 and all(entry == 0 for entry in top_rhs)
    y1_block = top_matrix[:, :100]
    y2_projection_dimension = 100 - (top_rank - y1_block.to_DM().rank())
    assert y2_projection_dimension == 60

    # Canonical globally invertible near-candidate: project onto ker(A), then
    # solve the second top recursion with all free coordinates set to zero.
    kernel = sp.Matrix.hstack(*a.nullspace())
    _, pivot_rows = kernel.T.rref()
    selected = kernel[list(pivot_rows), :]
    left_inverse = sp.zeros(6, 10)
    selected_inverse = selected.inv()
    for column, row in enumerate(pivot_rows):
        left_inverse[:, row] = selected_inverse[:, column]
    projection = kernel * left_inverse
    assert projection.rank() == 6 and projection * projection == projection
    assert a * projection == sp.zeros(10)

    canonical_y1 = sp.zeros(10)
    for column in range(10):
        solution, parameters = (a * a).gauss_jordan_solve(
            -a * c * projection[:, column]
        )
        canonical_y1[:, column] = solution.subs({p: 0 for p in parameters})
    assert a * a * canonical_y1 + a * c * projection == sp.zeros(10)

    e = sp.symbols("e")
    determinant = sp.factor((sp.eye(10) + e * canonical_y1 + e**2 * projection).det())
    assert determinant == (e**2 + 1)**6

    h0 = a * canonical_y1 + c * projection
    assert projection * h0 == h0
    next_residual = (
        a + c * canonical_y1 + d * projection
        - (canonical_y1 - 4 * projection) * h0
    )
    next_projected_rank = (a * next_residual).rank()
    assert next_projected_rank == 4

    print({
        "single_coefficient_necessary_ranks": (single_rank, single_augmented_rank),
        "all_G_equal_I_plus_eY_excluded": True,
        "two_coefficient_top_rank": top_rank,
        "two_coefficient_top_nullity": 200 - top_rank,
        "allowable_Y2_projection_dimension": y2_projection_dimension,
        "canonical_Y2_rank": projection.rank(),
        "canonical_gauge_determinant": determinant,
        "canonical_next_projected_residual_rank": next_projected_rank,
        "all_two_coefficient_gauges_excluded": False,
        "sectorial_or_weighted_metric_claim": False,
    })


if __name__ == "__main__":
    main()
