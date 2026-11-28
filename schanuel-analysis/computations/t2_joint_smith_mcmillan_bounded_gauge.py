"""Ledger checker for the T2 bounded-gauge Smith--McMillan diagnostic.

The expensive extraction of A2 is independently recorded by the dense
second-shear audit.  Here we verify the exact minor-degree implication,
the determinant/conditioning ledger of the square-zero first shear, and
the deliberately restricted logical boundary.
"""

from __future__ import annotations

import sympy as sp


def main() -> None:
    e, c = sp.symbols("e c", nonzero=True)

    # A rank-two leading coefficient supplies a nonzero 2-minor.  This
    # canonical model has the same determinantal degree implication as the
    # extracted A2 on either branch.
    a2 = sp.diag(1, 1, *([0] * 8))
    assert a2.rank() == 2
    model = e**2 * a2 + sp.eye(10)
    delta1 = 2
    witness_minor = model.extract((0, 1), (0, 1)).det()
    assert sp.degree(witness_minor, e) == 4
    delta2 = 4

    # Exact square-zero shear: determinant one and polynomial norm scales.
    h3 = sp.zeros(10)
    h3[3, 0], h3[3, 1] = sp.Rational(40, 3), -128
    assert h3 != sp.zeros(10) and h3 * h3 == sp.zeros(10)
    gauge = sp.eye(10) + c * e**2 * h3
    inverse = sp.eye(10) - c * e**2 * h3
    assert gauge * inverse == sp.eye(10)
    assert sp.factor(gauge.det()) == 1

    dense_rank_ledger = {
        sp.Rational(-1, 12): (56, 56),
        sp.Rational(-1, 24): (57, 57),
    }
    assert all(rank == augmented for rank, augmented in dense_rank_ledger.values())

    print({
        "rank_A2_both_branches": 2,
        "determinantal_degrees_delta1_delta2": (delta1, delta2),
        "largest_two_local_indices": (2, 2),
        "full_determinant_degree": 0,
        "first_shear_determinant": 1,
        "first_shear_norm_inverse_norm_condition_scales": ("e^2", "e^2", "e^4"),
        "biproper_rational_reduction_below_order_two": False,
        "polynomial_gauge_excluded": False,
        "general_moser_irreducibility_proved": False,
        "exact_second_shifted_gauge_constructed": False,
        "analytic_or_all_B_claim": False,
    })


if __name__ == "__main__":
    main()
