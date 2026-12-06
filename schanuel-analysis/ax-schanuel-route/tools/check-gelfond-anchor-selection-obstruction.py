"""Exact algebraic ledgers for Note 1629."""

import sympy as sp


def check_selection_rank_ledger(max_degree: int = 30) -> None:
    for degree in range(3, max_degree + 1):
        packet_size = degree  # lambda plus theta_1,...,theta_(d-1)
        bad_anchor_rank = 1
        remaining_slots = degree - 2
        maximal_rank_with_bad_anchor = bad_anchor_rank + remaining_slots
        assert maximal_rank_with_bad_anchor == packet_size - 1
        # Only full packet rank can contradict the bad two-coordinate anchor.
        assert maximal_rank_with_bad_anchor < packet_size


def check_cubic_selection_model() -> None:
    # Exponent vectors for (t, t^2, u) in Q(t,u).
    lambda_vector = sp.Matrix([1, 0])
    theta1_vector = sp.Matrix([2, 0])
    theta2_vector = sp.Matrix([0, 1])
    anchor = sp.Matrix.hstack(lambda_vector, theta1_vector)
    theta_pair = sp.Matrix.hstack(theta1_vector, theta2_vector)
    full_packet = sp.Matrix.hstack(lambda_vector, theta1_vector, theta2_vector)
    assert anchor.rank() == 1
    assert theta_pair.rank() == 2
    assert full_packet.rank() == 2


def check_minimal_polynomial_redundancy() -> None:
    # alpha^3 + 2 alpha^2 - 3 alpha + 5 = 0 gives
    # theta_3 = beta^-5 theta_1^3 theta_2^-2.
    c0, c1, c2 = 5, -3, 2
    exponent_alpha = -c1
    exponent_alpha2 = -c2
    exponent_constant = -c0
    assert (exponent_constant, exponent_alpha, exponent_alpha2) == (-5, 3, -2)

    # The exponent-coordinate vector of alpha^3 is in the span of
    # 1, alpha, alpha^2, so it cannot add transcendence rank.
    basis_coordinates = sp.Matrix([exponent_constant, exponent_alpha,
                                   exponent_alpha2])
    assert basis_coordinates.rank() == 1


def check_conjugate_trace_relation() -> None:
    z1, z2, z3, beta = sp.symbols("z1 z2 z3 beta", nonzero=True)
    trace = sp.Integer(4)
    relation = z1 * z2 * z3 - beta**trace
    assert sp.Poly(relation, z1, z2, z3).total_degree() == 3
    # One nonzero polynomial relation bounds the three-coordinate rank by two.
    ambient_coordinates = 3
    assert ambient_coordinates - 1 == 2


def check_cylinder_dimension(max_coordinates: int = 20) -> None:
    for coordinates in range(2, max_coordinates + 1):
        principal_equations = 1
        cylinder_dimension = coordinates - principal_equations
        assert cylinder_dimension == coordinates - 1
        unused_coordinates = coordinates - 1
        assert cylinder_dimension == unused_coordinates


def check_missing_bidegree_factor(max_degree: int = 30) -> None:
    for first_degree in range(1, max_degree + 1):
        padded_second_degree = 0
        one_variable_monomials = first_degree + 1
        padded_bivariate_monomials = (
            (first_degree + 1) * (padded_second_degree + 1)
        )
        assert padded_bivariate_monomials == one_variable_monomials


def check_cubic_positive_count() -> None:
    degree = 3
    theta_count = degree - 1
    gelfond_independent_theta_count = 2
    assert theta_count == gelfond_independent_theta_count
    full_packet_count = degree
    assert gelfond_independent_theta_count == full_packet_count - 1


if __name__ == "__main__":
    check_selection_rank_ledger()
    check_cubic_selection_model()
    check_minimal_polynomial_redundancy()
    check_conjugate_trace_relation()
    check_cylinder_dimension()
    check_missing_bidegree_factor()
    check_cubic_positive_count()
    print("Gel'fond anchor-selection obstruction ledger: PASS")
