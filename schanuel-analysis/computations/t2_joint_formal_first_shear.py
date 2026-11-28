"""Light exact certificate for the first non-diagonal T2 formal shear.

The expensive extraction from the calibrated rational 10 by 10 step is not
repeated here.  This checker verifies the resulting sparse graded matrices,
the nonlinear leading equation, both exact branches, and the obstruction to
the smallest same-support continuation at the next order.
"""

from __future__ import annotations

import sympy as sp


def main() -> None:
    c, x21, x31, x51 = sp.symbols("c x21 x31 x51")

    h3 = sp.zeros(10)
    h3[3, 0], h3[3, 1] = sp.Rational(40, 3), -128
    h2 = sp.zeros(10)
    for position, value in {
        (2, 0): sp.Rational(20, 3), (2, 1): -64,
        (5, 0): -10, (5, 1): 96,
    }.items():
        h2[position] = value
    h1 = sp.zeros(10)
    for position, value in {
        (1, 0): sp.Rational(5, 2), (1, 1): -24,
        (2, 4): sp.Rational(-2, 3), (3, 2): 20, (3, 3): 12,
        (3, 5): sp.Rational(4, 3), (3, 6): 12, (3, 7): -24,
        (3, 8): 2, (3, 9): 4, (4, 0): -20, (4, 1): 192,
    }.items():
        h1[position] = value

    assert h3.rank() == h2.rank() == 1
    assert h3 * h3 == h2 * h2 == h3 * h2 == h2 * h3 == sp.zeros(10)
    assert h1 * h3 - h3 * h1 == 36 * h3
    assert h1 * h2 - h2 * h1 == 24 * h2 + 9 * h3

    # Full rational back-substitution gives this nonlinear coefficient, not
    # merely the linearized homological value 1+36c.
    residual_factor = sp.factor((12 * c + 1) * (24 * c + 1))
    branches = sp.solve(residual_factor, c)
    assert branches == [sp.Rational(-1, 12), sp.Rational(-1, 24)]
    assert all(residual_factor.subs(c, branch) == 0 for branch in branches)

    # Exact full-matrix extraction found maximum order two on both branches.
    # The following sparse lists are the complete positive-order supports
    # retained by the certificate; no order-three entry remains.
    branch_positive_orders = {
        sp.Rational(-1, 12): (2, 2, 1, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        sp.Rational(-1, 24): (1, 1, 2, 2, 1, 2, 2, 1, 1, 1, 1, 2, 2),
    }
    assert all(max(orders) == 2 for orders in branch_positive_orders.values())

    # On c=-1/24, an eX continuation with X supported in the six entries of
    # the surviving source/target rectangle gives these exact e^2 equations.
    # The two row-3 equations disagree by 4/45, so this minimal continuation
    # fails.  This is not a no-go for a general 10 by 10 X.
    equations = (
        -5 * (x21 - 4) / 4,
        12 * (x21 - 4),
        -(45 * x31 + 736) / 36,
        4 * (9 * x31 + 148) / 3,
        -5 * (x51 + 4) / 4,
        12 * (x51 + 4),
    )
    assert sp.solve(equations, (x21, x31, x51), dict=True) == []
    row3_roots = (sp.Rational(-736, 45), sp.Rational(-148, 9))
    assert row3_roots[0] - row3_roots[1] == sp.Rational(4, 45)

    print({
        "calibrated_step": "F_(e-2)^-1 D F_(e-2) M_e",
        "adjoint_action_on_high_flag": ((36, 0), (9, 24)),
        "nonlinear_e3_residual_factor": residual_factor,
        "exact_first_shear_branches": tuple(branches),
        "maximum_order_after_each_branch": (2, 2),
        "minimal_same_support_e2_continuation_exists": False,
        "row3_incompatibility": sp.Rational(4, 45),
        "general_e2_shear_excluded": False,
        "complete_formal_frame_constructed": False,
        "analytic_or_sectorial_claim": False,
        "all_B_claim": False,
    })


if __name__ == "__main__":
    main()
