"""Lightweight exact A0-feedback obstruction for the canonical T2 candidate."""

import sympy as sp


def sparse(entries):
    matrix = sp.zeros(10)
    for (row, column), value in entries.items():
        matrix[row, column] = value
    return matrix


def main() -> None:
    x = sparse({
        (2, 0): sp.Rational(28243, 4770),
        (2, 1): sp.Rational(-848, 15),
        (2, 5): sp.Rational(2, 53),
        (3, 5): sp.Rational(-10, 159),
        (4, 0): sp.Rational(-1, 53),
    })
    # Only rows {0,1,5} and columns {2,3,4} can contribute to X A0 X.
    # Exact Laurent extraction from the calibrated first-shear matrix gives
    # zero in the first two rows and this final row.
    a0_relevant = sparse({
        (5, 2): -15,
        (5, 3): -9,
        (5, 4): sp.Rational(-1, 2),
    })
    feedback = x * a0_relevant * x
    expected = sparse({
        (2, 0): sp.Rational(-28240, 8427),
        (2, 1): 32,
        (3, 0): sp.Rational(141200, 25281),
        (3, 1): sp.Rational(-160, 3),
    })
    assert feedback == expected
    assert feedback.rank() == 1
    print({
        "branch": "-1/12",
        "candidate": "free parameters set to zero",
        "relevant_A0_entries": ((5, 2, -15), (5, 3, -9), (5, 4, "-1/2")),
        "X_A0_X_rank": 1,
        "X_A0_X_zero": False,
        "canonical_exact_second_shear": False,
        "full_44_parameter_quadratic_system_solved": False,
    })


if __name__ == "__main__":
    main()
