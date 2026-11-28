"""Exact quadratic-gauge frontier and final rank-one obstruction for T2."""

from __future__ import annotations

import pickle
from pathlib import Path

import sympy as sp


CACHE = Path(__file__).with_name("t2_joint_third_shear_coeff_cache.pkl")


def order_at_infinity(value: sp.Expr, e: sp.Symbol) -> int:
    numerator, denominator = sp.fraction(sp.cancel(value))
    if numerator == 0:
        return -10**9
    return sp.degree(numerator, e) - sp.degree(denominator, e)


def main() -> None:
    with CACHE.open("rb") as source:
        data = pickle.load(source)
    a, c, d, f = (data[key] for key in ("A1p", "A0p", "Am1p", "Am2p"))
    y1, y2, h0, h1 = (
        data[key] for key in ("Y1quad", "Y2quad", "H0quad", "H1quad")
    )
    assert (a.rank(), c.rank(), d.rank(), f.rank()) == (4, 9, 10, 10)
    assert y2.rank() == 6 and y2 * y2 == y2 and a * y2 == sp.zeros(10)

    # Exact e^3, e^2 and e^1 coefficients of BG=G(e-2)H.
    assert a * y2 == sp.zeros(10)
    assert a * y1 + c * y2 == y2 * h0
    assert a + c * y1 + d * y2 == (y1 - 4 * y2) * h0 + y2 * h1

    e = sp.symbols("e", real=True)
    gauge = sp.eye(10) + e * y1 + e**2 * y2
    quartic = 349 * e**4 - 740 * e**3 + 2550 * e**2 - 2620 * e + 1224
    determinant = sp.factor(gauge.det())
    assert determinant == (e**2 + 1)**4 * quartic / 1224
    assert sp.polys.polytools.count_roots(quartic, inf=-sp.oo, sup=sp.oo) == 0
    quotient, remainder = sp.div(quartic - 50 * e**4, e - 2)
    assert quotient == 299 * e**3 - 142 * e**2 + 2266 * e + 1912
    assert remainder == 5048

    inverse = gauge.inv(method="DM")
    inverse_orders = tuple(order_at_infinity(entry, e) for entry in inverse)
    assert max(inverse_orders) == 1
    leading_inverse = inverse.applyfunc(lambda entry: sp.limit(entry / e, e, sp.oo))
    assert leading_inverse.rank() == 1

    shift_linear = y1 - 4 * y2
    shift_constant = sp.eye(10) - 2 * y1 + 4 * y2
    constant_residual = (
        c + d * y1 + f * y2 - shift_linear * h1 - shift_constant * h0
    )
    final_obstruction = leading_inverse * constant_residual
    assert final_obstruction.rank() == 1 and final_obstruction != sp.zeros(10)

    # The fixed-Y2 first image invariant has a 60-dimensional affine space.
    variables = sp.symbols("z0:100")
    z = sp.Matrix(10, 10, variables)
    top = a * a * z + a * c * y2
    image_invariant = (
        a**3 + a * a * c * z + a * a * d * y2
        + a * c * a * z + a * c * c * y2
    )
    coefficient, rhs = sp.linear_eq_to_matrix(list(top) + list(image_invariant), variables)
    coefficient_rank = coefficient.to_DM().rank()
    assert coefficient_rank == coefficient.row_join(rhs).to_DM().rank() == 40

    # Restrict delta Y1 -> A1' delta Y1 to the 60-dimensional tangent space.
    # Its rank is the dynamics-visible dimension; its kernel is the invisible
    # gauge block used by the next linear residual solve.
    tangent_basis = coefficient.nullspace()
    assert len(tangent_basis) == 60
    visible_map = sp.Matrix.hstack(*(
        sp.Matrix(a * sp.Matrix(10, 10, list(direction)))
        for direction in tangent_basis
    ))
    visible_dimension = visible_map.to_DM().rank()
    invisible_dimension = len(tangent_basis) - visible_dimension
    assert (visible_dimension, invisible_dimension) == (1, 59)

    print({
        "quadratic_gauge_ranks": (y1.rank(), y2.rank()),
        "three_highest_intertwining_layers": True,
        "determinant": determinant,
        "quartic_real_roots": 0,
        "quartic_lower_bound_for_e_ge_2": "q(e) >= 50 e^4",
        "inverse_maximum_order": max(inverse_orders),
        "leading_inverse_rank": leading_inverse.rank(),
        "fixed_projection_first_invariant_dimension": 100 - coefficient_rank,
        "fixed_projection_dynamics_split": (
            visible_dimension, invisible_dimension
        ),
        "final_constant_obstruction_rank": final_obstruction.rank(),
        "candidate_actually_reduces_to_order_zero": False,
        "full_140_dimensional_family_classified": False,
        "conditional_wedge2_endpoint_condition_exponent": 6,
        "weighted_or_sectorial_gate_closed": False,
    })


if __name__ == "__main__":
    main()
