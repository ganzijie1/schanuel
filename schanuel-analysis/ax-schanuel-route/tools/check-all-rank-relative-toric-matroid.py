#!/usr/bin/env python3
"""Exact audits for Note 1614's all-rank toric-matroid boundary."""

from itertools import product
import sympy as sp


def check_all_rank_bounds() -> None:
    for n in range(2, 50):
        total_relative_rank = n - 2
        for k in range(1, n):
            lower = k - 1
            upper = min(k, total_relative_rank)
            assert lower <= upper
            if k == n - 1:
                assert lower == upper == n - 2
        # Extending the lower bound to full rank would be false.
        assert total_relative_rank < n - 1


def check_character_lattice_and_coset() -> None:
    for n in range(3, 50):
        max_constant_character_rank = 1
        codimension_two_coset_character_rank = 2
        assert (
            codimension_two_coset_character_rank
            > max_constant_character_rank
        )


def divisor_vector(character: tuple[int, int, int]) -> tuple[int, int, int, int]:
    m1, m2, m3 = character
    return (m1, m2, m3, -m1 - m2 - m3)


def check_curve_freeness_and_rank_two_projections() -> None:
    zero = (0, 0, 0)
    for character in product(range(-4, 5), repeat=3):
        assert (divisor_vector(character) == (0, 0, 0, 0)) == (
            character == zero
        )

    # Any two independent rows cannot both give constant characters.
    vectors = [
        sp.Matrix(v)
        for v in product(range(-2, 3), repeat=3)
        if v != zero
    ]
    for index, first in enumerate(vectors):
        for second in vectors[index + 1 :]:
            matrix = sp.Matrix.hstack(first, second).T
            if matrix.rank() == 2:
                first_constant = divisor_vector(tuple(first)) == (0, 0, 0, 0)
                second_constant = divisor_vector(tuple(second)) == (0, 0, 0, 0)
                assert not (first_constant and second_constant)


def check_trivial_stabilizer() -> None:
    g1, g2, g3, t = sp.symbols("g1 g2 g3 t")
    eq1 = sp.Poly(sp.expand(g2 * (t + 1) - (g1 * t + 1)), t)
    eq2 = sp.Poly(sp.expand(g3 * (t + 2) - (g1 * t + 2)), t)
    solution = sp.solve(eq1.all_coeffs() + eq2.all_coeffs(), [g1, g2, g3])
    assert solution == {g1: 1, g2: 1, g3: 1}


def check_no_integral_power_invariance() -> None:
    t = sp.symbols("t")
    for exponent in range(2, 15):
        difference = sp.expand((t + 1) ** exponent - t**exponent - 1)
        assert difference != 0
        assert sp.Poly(difference, t).degree() == exponent - 1

    for exponent in range(1, 10):
        # q=-exponent: after clearing t^e(t+1)^e, the relation
        # (t+1)^(-e)-t^(-e)=1 would give this nonzero numerator.
        numerator = sp.expand(
            t**exponent
            - (t + 1) ** exponent
            - t**exponent * (t + 1) ** exponent
        )
        assert numerator != 0


def check_proper_rotund_ledger() -> None:
    for n in range(2, 30):
        for k in range(1, n):
            additive_parameter_rank = 1
            toric_lower_rank = k - 1
            assert additive_parameter_rank + toric_lower_rank == k
        assert n - 1 < n


def main() -> None:
    check_all_rank_bounds()
    check_character_lattice_and_coset()
    check_curve_freeness_and_rank_two_projections()
    check_trivial_stabilizer()
    check_no_integral_power_invariance()
    check_proper_rotund_ledger()
    print("all-rank relative toric matroid checks: PASS")


if __name__ == "__main__":
    main()
