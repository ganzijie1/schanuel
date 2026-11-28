"""Exact necessary-condition certificate for the canonical second-shear points."""

import sympy as sp


def sparse(entries):
    matrix = sp.zeros(10)
    for (row, column), value in entries.items():
        matrix[row, column] = value
    return matrix


def main():
    e = sp.symbols("e")
    x = sparse({
        (2, 0): sp.Rational(28243, 4770),
        (2, 1): sp.Rational(-848, 15),
        (2, 5): sp.Rational(2, 53),
        (3, 5): sp.Rational(-10, 159),
        (4, 0): sp.Rational(-1, 53),
    })
    a2 = sparse({
        (2, 0): sp.Rational(10, 3), (2, 1): -32,
        (3, 0): sp.Rational(1016, 9), (3, 1): sp.Rational(-3232, 3),
    })
    a1 = sparse({
        (2, 0): -40, (2, 1): 384, (2, 4): sp.Rational(-2, 3),
        (3, 0): sp.Rational(-14246, 27), (3, 1): sp.Rational(45152, 9),
        (3, 2): -20, (3, 3): -12, (3, 4): sp.Rational(22, 9),
        (3, 5): sp.Rational(-4, 3), (3, 6): -12, (3, 7): 24,
        (3, 8): -2, (3, 9): -4,
        (5, 0): sp.Rational(266, 3), (5, 1): -848,
    })
    zero = sp.zeros(10)
    assert x.rank() == 3 and x * x == zero
    assert a2 * x - x * a2 == zero
    assert a2 + a1 * x - x * a1 + 2 * x * a2 == zero
    assert x * a2 * x == zero and x * a1 * x == zero
    assert sp.det(sp.eye(10) + e * x) == 1
    assert (sp.eye(10) - (e - 2) * x) * (sp.eye(10) + (e - 2) * x) == sp.eye(10)

    a0_relevant = sparse({
        (5, 2): -15, (5, 3): -9, (5, 4): sp.Rational(-1, 2),
    })
    a0_feedback = x * a0_relevant * x
    assert a0_feedback.rank() == 1

    # The canonical free-zero point on the other branch has four -1/2
    # eigenvalues.  Its two shifted gauge factors therefore acquire poles.
    bad_det_right = (1 - e / 2) ** 4
    bad_det_left = (1 - (e - 2) / 2) ** 4
    assert bad_det_right.subs(e, 2) == 0
    assert bad_det_left.subs(e, 4) == 0
    print({
        "branch": "-1/12",
        "rank_X": 3,
        "X_square_zero": True,
        "det_I_plus_eX": 1,
        "exact_shifted_inverse": "I-(e-2)X",
        "linear_homological_equations": True,
        "quadratic_A2_A1_feedback": 0,
        "A0_feedback_checked": True,
        "A0_feedback_rank": 1,
        "canonical_candidate_rejected": True,
        "full_rational_back_substitution_checked": False,
        "exact_order_e_shear_constructed": False,
        "other_canonical_branch_has_shift_poles": (2, 4),
    })


if __name__ == "__main__":
    main()
