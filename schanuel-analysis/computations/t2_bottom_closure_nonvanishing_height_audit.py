"""Low-memory checker for the T2 bottom closure and conditional height bound.

There is deliberately no finite-B scan.  The actual calculation is symbolic
in t=B-1; the height part checks the fixed-dimensional denominator calculus.
"""

from pathlib import Path
from functools import reduce

import sympy as sp

from t2_bottom_plucker_content import induced_covectors
from t2_grassmann_graph_state import kernel_basis
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers


FIXED_BOTTOM_FORM = sp.Matrix(
    [
        [0, -sp.Rational(61, 27), 0, -sp.Rational(1, 9),
         -sp.Rational(2, 9), sp.Rational(1, 9), 0, -sp.Rational(4, 9)],
        [0, 0, sp.Rational(14, 9), sp.Rational(1, 6),
         sp.Rational(1, 3), sp.Rational(1, 2), -sp.Rational(14, 9), 0],
    ]
)


def symbolic_bottom_identity():
    t = sp.symbols("t", positive=True, integer=True)
    bottom = induced_covectors(t)
    gauge = diagonal_powers(t, UPPER_COL_J)
    transformed = sp.simplify(bottom * gauge.inv() * kernel_basis())
    row_scale = sp.diag(t**-2, t)
    assert transformed == row_scale * FIXED_BOTTOM_FORM
    assert sp.factor(row_scale.det()) == 1 / t
    assert FIXED_BOTTOM_FORM.rank() == 2

    # In the constant flag, the first two columns span the invariant
    # hyperbolic plane W.  The exact terminal form kills this plane.
    flag = constant_flag_basis()
    assert FIXED_BOTTOM_FORM * flag[:, :2] == sp.zeros(2, 2)

    # Multiplication by 54*t^2 clears (2.1), and every resulting entry has
    # absolute value at most 122*t^3 for t>=1.  This is a direct polynomial
    # height certificate for the bottom functional.
    cleared = sp.simplify(54 * t**2 * transformed)
    assert all(sp.denom(value) == 1 for value in cleared)
    polynomials = [sp.Poly(value, t) for value in cleared]
    assert max(poly.degree() for poly in polynomials if poly) <= 3
    coefficient_l1 = max(
        sum(abs(int(coefficient)) for coefficient in poly.all_coeffs())
        for poly in polynomials if poly
    )
    assert coefficient_l1 <= 122

    # Independently recover the primitive bottom content.  There are only 45
    # fixed-size minors, so this remains a low-memory symbolic calculation.
    minors = [
        sp.factor(bottom.extract([0, 1], [i, j]).det())
        for i in range(10) for j in range(i + 1, 10)
    ]
    nonzero = [value for value in minors if value]
    assert len(nonzero) == 21
    cleared = [sp.factor(243 * t**3 * value) for value in nonzero]
    polynomial_gcd = reduce(
        sp.gcd, (sp.Poly(value, t, domain=sp.ZZ) for value in cleared)
    )
    assert polynomial_gcd.as_expr() == 2 * t**3
    primitive_cluster = [sp.factor(value / (2 * t**3)) for value in cleared]
    assert -183 in primitive_cluster and -36 in primitive_cluster
    assert 427 * t**4 in primitive_cluster
    # The two constants force every evaluated gcd to divide 3.  If 3|t,
    # substitution t=3u makes every cluster polynomial divisible by 3, while
    # -183 is not divisible by 9.  If 3 does not divide t, 427*t^4 is nonzero
    # modulo 3.  This proves the two exact content branches.
    u = sp.symbols("u", integer=True)
    assert all(
        all(int(coefficient) % 3 == 0 for coefficient in
            sp.Poly(value.subs(t, 3 * u), u, domain=sp.ZZ).all_coeffs())
        for value in primitive_cluster
    )
    assert 183 % 9 != 0 and 427 % 3 != 0
    return t, row_scale.det(), coefficient_l1, polynomial_gcd.as_expr()


def fixed_dimension_height_calculus():
    # Suppose all numerators and the common denominator of each local r x r
    # map are <= H, and those of the input vector are <= X.  Matrix-vector
    # multiplication has common denominator <= H*X and numerator <= r*H*X.
    r, steps, base, constant, degree = sp.symbols(
        "r n B C d", integer=True, positive=True
    )
    local_height = constant * (base + 1) ** degree
    initial_height = constant * (base + 1) ** degree
    terminal_height = constant * (base + 1) ** degree
    orbit_height = sp.factor(
        initial_height * (r * local_height) ** steps
    )
    scalar_denominator_bound = sp.factor(terminal_height * orbit_height)
    expected = sp.factor(
        r**steps * constant ** (steps + 2)
        * (base + 1) ** (degree * (steps + 2))
    )
    assert sp.factor(scalar_denominator_bound - expected) == 0

    # With steps<=B, r,C fixed and B>=1, the logarithm is bounded by a
    # constant multiple of B*log(B+1).  Record the exact exponent that is
    # consumed before this elementary asymptotic simplification.
    at_most_B_steps = expected.subs(steps, base)
    exponent_of_base_plus_one = degree * (base + 2)
    assert at_most_B_steps == (
        r**base * constant ** (base + 2)
        * (base + 1) ** exponent_of_base_plus_one
    )
    return expected, at_most_B_steps, exponent_of_base_plus_one


def main():
    root = Path(__file__).resolve().parents[1]
    report = (root / "T2-BOTTOM-CLOSURE-NONVANISHING-HEIGHT-AUDIT.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "reciprocal height is not an independent bottom gate",
        "det(F Z_B) != 0",
        "D_B tau_B != 0",
        "exp(-C_2 B log(B+1))",
        "No bounded computation below is used as an all-parameter theorem",
    ):
        assert anchor in report

    (
        t, scale_determinant, bottom_coefficient_l1, bottom_minor_gcd
    ) = symbolic_bottom_identity()
    general_bound, B_step_bound, exponent = fixed_dimension_height_calculus()
    print({
        "bottom_identity_symbolic_in": t,
        "bottom_row_scale_determinant": scale_determinant,
        "fixed_bottom_rank": FIXED_BOTTOM_FORM.rank(),
        "fixed_invariant_plane_annihilated": True,
        "bottom_clearing_denominator": "54*t^2",
        "bottom_cleared_degree_at_most": 3,
        "bottom_cleared_coefficient_l1_at_most": bottom_coefficient_l1,
        "cleared_bottom_minor_polynomial_gcd": bottom_minor_gcd,
        "bottom_primitive_content": (
            "-2/81 if B == 1 mod 3; -2/243 otherwise"
        ),
        "general_scalar_denominator_bound": general_bound,
        "at_most_B_step_bound": B_step_bound,
        "base_plus_one_exponent": exponent,
        "conditional_reciprocal_height": "exp(-O(B log(B+1)))",
        "all_B_nonvanishing_proved": False,
        "finite_sample_extrapolation_used": False,
        "T2_BOTTOM_CLOSURE_NONVANISHING_HEIGHT_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
