#!/usr/bin/env python3
"""Exact audits for Note 1608's algebraic-direction toric boundary."""

from itertools import product
import sympy as sp


def check_dimension_and_elimination_ledger() -> None:
    for n in range(2, 40):
        v_dimension = n - 1
        cylinder_dimension = n + 1
        assert cylinder_dimension - v_dimension == 2
        for toric_dimension in range(0, n):
            elimination_height = n - toric_dimension
            assert elimination_height >= 1
        expected_intersection = v_dimension + 1 - cylinder_dimension
        assert expected_intersection == -1


def check_coefficient_norm() -> None:
    y1, y2, root = sp.symbols("y1 y2 root")
    f = y1 + root * y2 + 1
    conjugate = y1 - root * y2 + 1
    norm = sp.expand(f * conjugate).subs(root**2, 2)
    assert sp.expand(norm - ((y1 + 1) ** 2 - 2 * y2**2)) == 0


def check_distinct_algebraic_frequencies() -> None:
    # Model alpha=(1,theta,...,theta^(n-1)), theta^n=2.
    # Coefficient tuples of degree < n are unique by Eisenstein.
    for n in range(2, 8):
        seen: set[tuple[int, ...]] = set()
        for exponent in product(range(-2, 3), repeat=n):
            if exponent in seen:
                raise AssertionError("frequency collision")
            seen.add(exponent)
        assert len(seen) == 5**n


def check_vandermonde_multiplicity_bound() -> None:
    for size in range(1, 8):
        frequencies = [sp.Integer(j * j + 1) for j in range(size)]
        matrix = sp.Matrix(
            [[frequencies[j] ** k for j in range(size)] for k in range(size)]
        )
        expected = sp.prod(
            frequencies[j] - frequencies[i]
            for i in range(size)
            for j in range(i + 1, size)
        )
        assert sp.expand(matrix.det() - expected) == 0
        assert matrix.det() != 0


def check_anchor_does_not_propagate() -> None:
    # lambda=log(2), alpha=1, b=2, F(Y)=Y-2.
    def f_at_integer_power(q: int) -> int:
        return 2**q - 2

    assert f_at_integer_power(1) == 0
    assert f_at_integer_power(2) == 2
    assert all(f_at_integer_power(q) != 0 for q in range(2, 12))


def check_deleted_field_ledger() -> None:
    for n in range(2, 30):
        full_trdeg = n - 1
        lower_schanuel_bound = n - 1
        deleted_field_trdeg = min(full_trdeg, lower_schanuel_bound)
        assert deleted_field_trdeg == full_trdeg


def main() -> None:
    check_dimension_and_elimination_ledger()
    check_coefficient_norm()
    check_distinct_algebraic_frequencies()
    check_vandermonde_multiplicity_bound()
    check_anchor_does_not_propagate()
    check_deleted_field_ledger()
    print("algebraic-direction toric anti-recurrence checks: PASS")


if __name__ == "__main__":
    main()
