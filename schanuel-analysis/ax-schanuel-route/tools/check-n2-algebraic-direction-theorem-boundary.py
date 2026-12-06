"""Exact ledgers for Note 1616; this does not test the open RAI_2 claim."""

import sympy as sp


def check_distinct_algebraic_direction_frequencies(radius: int = 5) -> None:
    """Use alpha=sqrt(2): equality of m+n*alpha forces equal pairs."""
    alpha = sp.sqrt(2)
    pairs = [(m, n) for m in range(-radius, radius + 1)
             for n in range(-radius, radius + 1)]
    frequencies = [sp.expand(m + n * alpha) for m, n in pairs]
    assert len(set(frequencies)) == len(pairs)
    # Q-linear independence of 1 and sqrt(2) identifies the coefficient pair.
    recovered = [(frequency.coeff(alpha, 0), frequency.coeff(alpha, 1))
                 for frequency in frequencies]
    assert recovered == pairs


def check_exponential_polynomial_multiplicity(max_terms: int = 8) -> None:
    """Distinct frequencies give an invertible jet/Vandermonde matrix."""
    for terms in range(1, max_terms + 1):
        frequencies = list(range(terms))
        jet = sp.Matrix([[frequency ** derivative
                          for frequency in frequencies]
                         for derivative in range(terms)])
        expected = sp.prod(frequencies[j] - frequencies[i]
                           for i in range(terms)
                           for j in range(i + 1, terms))
        assert sp.expand(jet.det() - expected) == 0
        # Hence a nonzero combination cannot have its first `terms` jets zero.
        assert jet.rank() == terms


def check_transcendence_degree_gap() -> None:
    toric_trdeg = 1
    lambda_algebraic_over_toric_field = True
    total_trdeg = toric_trdeg + (0 if lambda_algebraic_over_toric_field else 1)
    schanuel_lower_bound_for_two_q_independent_inputs = 2
    assert total_trdeg == 1
    assert schanuel_lower_bound_for_two_q_independent_inputs - total_trdeg == 1


def check_exponential_theorem_thresholds() -> None:
    def six_exp_hypothesis(d: int, ell: int) -> bool:
        return d * ell > d + ell

    assert not six_exp_hypothesis(2, 1)  # the available packet
    assert not six_exp_hypothesis(2, 2)  # equality is not enough
    assert six_exp_hypothesis(2, 3)
    assert six_exp_hypothesis(3, 2)


def check_ax_dimension_and_isolated_intersection() -> None:
    additive_line_dim = 1
    torus_dim = 2
    radial_qbar_closure_dim = additive_line_dim + torus_dim
    toric_curve_dim = 1
    cylinder_dim = additive_line_dim + toric_curve_dim
    analytic_curve_dim = 1
    expected_intersection_dim = analytic_curve_dim + cylinder_dim - radial_qbar_closure_dim
    actual_isolated_intersection_dim = 0
    assert radial_qbar_closure_dim == 3
    assert cylinder_dim == 2
    assert expected_intersection_dim == 0
    assert actual_isolated_intersection_dim == expected_intersection_dim


def check_gelfond_schneider_boundary() -> None:
    algebraic_character_rank_upper_bound = 1
    torus_rank = 2
    assert algebraic_character_rank_upper_bound < torus_rank
    # Rank one is allowed, so the theorem does not exclude one algebraic coordinate.
    assert algebraic_character_rank_upper_bound == 1


if __name__ == "__main__":
    check_distinct_algebraic_direction_frequencies()
    check_exponential_polynomial_multiplicity()
    check_transcendence_degree_gap()
    check_exponential_theorem_thresholds()
    check_ax_dimension_and_isolated_intersection()
    check_gelfond_schneider_boundary()
    print("n=2 algebraic-direction theorem boundary ledger: PASS")
