"""All-order formal and complete rational audit for the T2 Sylvester blocks.

The formal calculation uses a sheared descriptor form at t=1/e.  The
rational calculation clears denominators after vectorization and applies a
pole-orbit endpoint argument; an exact resultant certifies zero positive
shift dispersion.
"""

from __future__ import annotations

import sympy as sp

from t2_kernel_sylvester_formal import exact_blocks


def coefficient(matrix, variable, order):
    return matrix.applyfunc(
        lambda value: sp.expand(
            sp.series(value, variable, 0, order + 1).removeO()
        ).coeff(variable, order)
    )


def formal_descriptor_data(diagonal, extensions, e):
    t = sp.symbols("t")
    phi = t / (1 - 2*t)
    left_shear = sp.diag(1, 1/t)
    right_shear = sp.diag(1, t)
    jordan_basis = sp.Matrix([[1, sp.Rational(1, 3)], [1, 0]])

    abar = (
        t * jordan_basis.inv() * left_shear.inv()
        * diagonal[0].subs(e, 1/t) * left_shear * jordan_basis
    ).applyfunc(sp.cancel)
    h = (
        jordan_basis.inv() * left_shear.inv()
        * left_shear.subs(t, phi) * jordan_basis
    ).applyfunc(sp.cancel)

    a0, a1, a2 = [coefficient(abar, t, order) for order in range(3)]
    h0, h1 = [coefficient(h, t, order) for order in range(2)]
    assert a0 == sp.Matrix([[0, 1], [0, 0]])
    assert a1 == sp.Matrix([[-5, -1], [0, 1]])
    assert a2 == sp.Matrix([[-2, sp.Rational(5, 6)], [-6, -2]])
    assert h0 == sp.eye(2)
    assert h1 == sp.Matrix([[-2, 0], [6, 0]])

    # For a prospective leading first row r of Y_n, the row-two equation
    # two orders later is (A2-H1)_{21} r.  Shift-derivative and right-block
    # terms vanish on this row because Y_n has zero second row.
    effective_resonance = sp.simplify((a2 - h1)[1, 0])
    assert effective_resonance == -12

    channels = []
    for index in range(1, 4):
        right = (
            right_shear.subs(t, phi) * diagonal[index].subs(e, 1/t)
            * right_shear.inv()
        ).applyfunc(sp.cancel)
        forcing = (
            t * jordan_basis.inv() * left_shear.inv()
            * extensions[index - 1].subs(e, 1/t) * right_shear.inv()
        ).applyfunc(sp.cancel)
        b0 = coefficient(right, t, 0)
        g0 = coefficient(forcing, t, 0)
        g1 = coefficient(forcing, t, 1)
        assert b0 == sp.eye(2)

        # Order zero fixes row two of Y_0.  Order one's row-two equation is
        # the only initial compatibility condition not automatic from the
        # all-order induction.
        u, v = sp.symbols(f"u_{index} v_{index}")
        y0 = sp.Matrix([[u, v], [g0[0, 0], g0[0, 1]]])
        initial_compatibility = (
            (a1 - sp.eye(2))*y0 - g1
        )[1, :].applyfunc(sp.simplify)
        assert initial_compatibility == sp.zeros(1, 2)
        assert g0[1, :] == sp.zeros(1, 2)
        channels.append({
            "channel": index,
            "B0": b0,
            "G0": g0,
            "G1": g1,
            "initial_compatibility": True,
        })

    return {
        "A0": a0,
        "A1": a1,
        "A2": a2,
        "H0": h0,
        "H1": h1,
        "effective_second_order_resonance": effective_resonance,
        "channels": channels,
    }


def polynomialized_system(left, right, target, e):
    # Column-major vectorization gives
    # (I tensor left)x(e) - (right^T tensor I)x(e-2) = vec(target).
    leading = sp.kronecker_product(sp.eye(2), left)
    trailing = -sp.kronecker_product(right.T, sp.eye(2))
    target_vector = sp.Matrix([
        target[0, 0], target[1, 0], target[0, 1], target[1, 1]
    ])
    common_denominator = sp.Integer(1)
    for value in list(leading) + list(trailing) + list(target_vector):
        common_denominator = sp.lcm(
            common_denominator, sp.denom(sp.cancel(value))
        )
    leading = (common_denominator * leading).applyfunc(sp.cancel)
    trailing = (common_denominator * trailing).applyfunc(sp.cancel)
    target_vector = (common_denominator * target_vector).applyfunc(sp.cancel)
    assert all(sp.denom(value) == 1 for value in leading)
    assert all(sp.denom(value) == 1 for value in trailing)
    assert all(sp.denom(value) == 1 for value in target_vector)
    return common_denominator, leading, trailing, target_vector


def degree_one_exclusion(left, right, target, e, channel):
    variables = sp.symbols(f"p{channel}_0:8")
    candidate = sp.Matrix(2, 2, [
        variables[2*entry] * e + variables[2*entry + 1]
        for entry in range(4)
    ])
    residual = (
        left*candidate - candidate.subs(e, e - 2)*right - target
    ).applyfunc(sp.together)
    equations = []
    for value in residual:
        equations.extend(sp.Poly(sp.fraction(value)[0], e).all_coeffs())
    matrix, rhs = sp.linear_eq_to_matrix(equations, variables)
    rank = matrix.rank()
    augmented_rank = matrix.row_join(rhs).rank()
    assert rank == 8 and augmented_rank == 9
    return {
        "coefficient_rank": rank,
        "augmented_rank": augmented_rank,
        "polynomial_solution_degree_at_most_one": False,
    }


def rational_pole_audit(diagonal, extensions, e):
    shift_index = sp.symbols("m")
    channels = []
    for index in range(1, 4):
        denominator, leading, trailing, _ = polynomialized_system(
            diagonal[0], diagonal[index], extensions[index - 1], e
        )
        leading_det = sp.factor(leading.det())
        trailing_det = sp.factor(trailing.det())
        leading_squarefree = sp.Poly(leading_det, e).sqf_part().monic()
        trailing_squarefree = sp.Poly(trailing_det, e).sqf_part().monic()
        dispersion_resultant = sp.Poly(sp.resultant(
            leading_squarefree.as_expr(),
            trailing_squarefree.as_expr().subs(e, e + 2*shift_index),
            e,
        ), shift_index)
        rational_roots = dispersion_resultant.ground_roots()
        positive_integer_roots = sorted(
            root for root in rational_roots
            if root.is_Integer and root > 0
        )
        assert not positive_integer_roots
        degree_audit = degree_one_exclusion(
            diagonal[0], diagonal[index], extensions[index - 1], e, index
        )
        channels.append({
            "channel": index,
            "clearing_denominator": sp.factor(denominator),
            "leading_determinant": leading_det,
            "trailing_determinant": trailing_det,
            "dispersion_resultant_degree": dispersion_resultant.degree(),
            "rational_shift_roots": rational_roots,
            "positive_integer_shift_roots": positive_integer_roots,
            **degree_audit,
        })
    return channels


def main():
    e, diagonal, extensions = exact_blocks()
    formal = formal_descriptor_data(diagonal, extensions, e)
    rational = rational_pole_audit(diagonal, extensions, e)
    print({
        "shift": "e -> e-2",
        "formal_descriptor": formal,
        "rational_pole_channels": rational,
        "formal_solution_to_all_orders": True,
        "formal_solution_unique_in_Q_Laurent_series": True,
        "formal_homogeneous_Laurent_solution_dimension": 0,
        "convergence_claim": False,
        "universal_finite_pole_denominator": 1,
        "rational_solution_exists": False,
        "all_B_projection_claim": False,
    })


if __name__ == "__main__":
    main()
