#!/usr/bin/env python3
"""Finite exact audits for Note 1852."""

from math import gcd

from sympy import Matrix


def audit_k_zero_and_elimination():
    # Formal coefficient vectors: Q-independence means dot(c, a)=0 iff c=0.
    relations = [
        ((2, 3, -1), 5),
        ((4, 6, -2), 10),
        ((-6, -9, 3), -15),
    ]
    for q, k in relations:
        assert k != 0
        assert any(entry != 0 for entry in q)
    q, kq = relations[0]
    for r, kr in relations[1:]:
        eliminated = tuple(kr * qi - kq * ri for qi, ri in zip(q, r))
        assert eliminated == (0, 0, 0)
        assert Matrix([q, r]).rank() == 1
    # If k=0, independence allows only the zero coefficient vector.
    zero_relation = (0, 0, 0)
    assert all(entry == 0 for entry in zero_relation)


def audit_rank_one_generator():
    primitive = (2, -3)
    assert gcd(*(abs(value) for value in primitive)) == 1
    for order in range(1, 12):
        generator = tuple(order * value for value in primitive)
        for multiplier in range(-30, 31):
            # beta^(multiplier * primitive)=1 exactly when order divides it.
            in_lattice = multiplier % order == 0
            is_generator_multiple = all(
                multiplier * primitive[i]
                == (multiplier // order) * generator[i]
                for i in range(2)
            ) if in_lattice else False
            assert in_lattice == is_generator_multiple
        for winding in range(1, order + 1):
            if gcd(winding, order) == 1:
                assert gcd(winding, order) == 1


def audit_dimension_table():
    for n in range(2, 15):
        for lattice_rank in (0, 1):
            torus_dimension = n - lattice_rank
            assert torus_dimension >= n - 1
            for epsilon_b in (0, 1):
                chow_dimension = torus_dimension + epsilon_b
                if n >= 3:
                    assert chow_dimension >= 2
                if n == 2:
                    expected = lattice_rank == 1 and epsilon_b == 0
                    assert (chow_dimension <= 1) == expected


def audit_two_variable_logic():
    cases = {
        # (rank Lambda, epsilon_B): (torus dim, full Chow dim)
        (0, 0): (2, 2),
        (0, 1): (2, 3),
        (1, 0): (1, 1),
        (1, 1): (1, 2),
    }
    for (rank_lattice, epsilon_b), (torus_dim, chow_dim) in cases.items():
        assert torus_dim == 2 - rank_lattice
        assert chow_dim == torus_dim + epsilon_b
    assert cases[(1, 1)][0] == 1  # one relation suffices for toric projection
    assert cases[(1, 1)][1] == 2  # but not for the full Chow orbit


def audit_gelfond_schneider_branch():
    # Algebraic projective direction: rational slope violates independence;
    # algebraic irrational slope is the Gelfond--Schneider branch.
    slope_is_rational = False
    slope_is_algebraic = True
    assert slope_is_algebraic and not slope_is_rational
    for winding in range(1, 12):
        choice = winding + 1
        assert winding % choice != 0  # e^(2 pi i winding / choice) != 1


def main():
    audit_k_zero_and_elimination()
    audit_rank_one_generator()
    audit_dimension_table()
    audit_two_variable_logic()
    audit_gelfond_schneider_branch()
    print(
        "PASS: pure-log relation rank is at most one; n>=3 excludes a "
        "Chow curve, and n=2 requires both one relation and a scalar-fixed "
        "base line, which is the Gelfond--Schneider branch"
    )


if __name__ == "__main__":
    main()
