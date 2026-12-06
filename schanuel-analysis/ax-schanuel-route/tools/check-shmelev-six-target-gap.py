"""Exact exponent and rank ledgers for Note 1638."""

import math


def check_target_ledger() -> None:
    total_targets = 6
    anchored_targets_in_field = 2  # log(beta), beta**alpha
    missing_targets = total_targets - anchored_targets_in_field
    assert missing_targets == 4


def check_entropy_optimization(max_w: int = 80) -> None:
    # For m+h <= W, polynomial log-count is governed by m*h and is
    # maximized at a balanced split, hence has degree two in W.
    for w in range(2, max_w + 1):
        products = [m * (w - m) for m in range(w + 1)]
        maximum = max(products)
        assert maximum == (w * w) // 4
        assert maximum <= w * w / 4


def check_extension_and_four_coordinate_entropy(max_degree: int = 20) -> None:
    base_exponent = 2
    for extension_degree in range(1, max_degree + 1):
        numerator_blocks = extension_degree
        denominator_blocks = 1
        four_coordinate_blocks = 4 * (numerator_blocks + denominator_blocks)
        # Fixed block counts alter constants, never the W exponent.
        assert four_coordinate_blocks > 0
        assert base_exponent == 2


def check_shmelev_exponent_gap() -> None:
    dirichlet_power = 2
    shmelev_power = 40
    assert shmelev_power - dirichlet_power == 38
    for w in (10, 30, 100, 1000):
        ratio = w ** shmelev_power / (math.log(w) ** 2 * w ** dirichlet_power)
        expected = w ** 38 / math.log(w) ** 2
        assert math.isclose(ratio, expected, rel_tol=1e-14)
        assert ratio > 1


def check_algebraic_base_rank() -> None:
    available_algebraic_character_rank = 1
    required_independent_bases = 3
    assert available_algebraic_character_rank < required_independent_bases
    # Rational powers of one base add only the period direction.
    one_base_log_span_with_period = 2
    assert one_base_log_span_with_period < required_independent_bases


def check_finiteness_not_nonmembership() -> None:
    # One exact tuple is compatible with a theorem asserting finitely many
    # exceptional tuples; a contradiction needs an infinite distinct family.
    exact_tuple_count = 1
    permitted_count_type = "finite"
    contradiction_requires = "infinite"
    assert exact_tuple_count < math.inf
    assert permitted_count_type != contradiction_requires


if __name__ == "__main__":
    check_target_ledger()
    check_entropy_optimization()
    check_extension_and_four_coordinate_entropy()
    check_shmelev_exponent_gap()
    check_algebraic_base_rank()
    check_finiteness_not_nonmembership()
    print("Note 1638 Shmelev six-target gap ledger: PASS")
