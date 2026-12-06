"""Exact ledgers for Note 1631."""

import math

import sympy as sp


x, y = sp.symbols("x y")


def check_riemann_roch_and_different(max_degree: int = 30) -> None:
    for a in range(1, max_degree + 1):
        for b in range(1, max_degree + 1):
            genus = (a - 1) * (b - 1)
            pole_bound = 2 * a + 2 * b
            zero_bound = 2 * genus - 2 + pole_bound
            assert zero_bound == 2 * a * b

            different_degree = 2 * genus - 2 + 2 * a
            assert different_degree == 2 * b * (a - 1)

            raw_discriminant_degree_bound = (2 * a - 1) * b
            assert different_degree <= raw_discriminant_degree_bound


def check_singularity_consumes_budget(max_degree: int = 20) -> None:
    for a in range(2, max_degree + 1):
        for b in range(2, max_degree + 1):
            arithmetic_genus = (a - 1) * (b - 1)
            for delta in range(arithmetic_genus + 1):
                normalized_genus = arithmetic_genus - delta
                zero_bound = (
                    2 * normalized_genus - 2 + 2 * a + 2 * b
                )
                assert zero_bound == 2 * a * b - 2 * delta
                assert zero_bound <= 2 * a * b


def l1_norm(poly: sp.Expr, *variables: sp.Symbol) -> int:
    return sum(abs(int(c)) for c in sp.Poly(poly, *variables).coeffs())


def check_resultant_degree_and_height() -> None:
    alpha = sp.Integer(2)
    examples = [
        x**2 + (y + 1) * x + y**2 + 2,
        x**3 + (y**2 + 1) * x + y**3 + y + 1,
        (y + 2) * x**2 + (y**2 + 1) * x + y**2 + 3,
    ]
    for relation in examples:
        a = sp.degree(relation, x)
        b = sp.degree(relation, y)
        radial = sp.expand(
            sp.diff(relation, x) + alpha * y * sp.diff(relation, y)
        )
        tangency_resultant = sp.resultant(relation, radial, x)
        assert tangency_resultant != 0
        assert sp.degree(tangency_resultant, y) <= 2 * a * b

        lhs = l1_norm(tangency_resultant, y)
        rhs = (
            math.factorial(2 * a)
            * l1_norm(relation, x, y) ** a
            * l1_norm(radial, x, y) ** a
        )
        assert lhs <= rhs

        derivative = sp.diff(relation, x)
        discriminant_resultant = sp.resultant(relation, derivative, x)
        assert sp.degree(discriminant_resultant, y) <= (2 * a - 1) * b
        disc_rhs = (
            math.factorial(2 * a - 1)
            * l1_norm(relation, x, y) ** (a - 1)
            * l1_norm(derivative, x, y) ** a
        )
        assert l1_norm(discriminant_resultant, y) <= disc_rhs


def check_no_double_counting() -> None:
    local_multiplicities = [1, 2, 4, 3]
    distinct_points = len(local_multiplicities)
    total_intersection_multiplicity = sum(local_multiplicities)
    assert distinct_points == 4
    assert total_intersection_multiplicity == 10
    assert distinct_points * total_intersection_multiplicity == 40
    # The divisor/Bezout budget uses 10, never 40.
    bezout_budget = total_intersection_multiplicity
    assert bezout_budget != distinct_points * total_intersection_multiplicity


def check_complexity_normalization(max_total_degree: int = 50) -> None:
    for total_degree in range(2, max_total_degree + 1):
        for a in range(1, total_degree):
            b = total_degree - a
            tangency_budget = 2 * a * b
            coefficient_count = (a + 1) * (b + 1)
            assert tangency_budget <= 2 * coefficient_count
            assert a * b <= total_degree**2 // 4


if __name__ == "__main__":
    check_riemann_roch_and_different()
    check_singularity_consumes_budget()
    check_resultant_degree_and_height()
    check_no_double_counting()
    check_complexity_normalization()
    print("relation-curve tangency/discriminant ledger: PASS")
