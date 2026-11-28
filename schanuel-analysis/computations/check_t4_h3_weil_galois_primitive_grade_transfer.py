#!/usr/bin/env python3
"""Finite checks for the Weil/Galois primitive-grade transfer audit."""

from fractions import Fraction
from itertools import product
from math import gcd


def cyclic_quadratic_module_check(p: int = 5) -> None:
    units = [u for u in range(1, p) if gcd(u, p) == 1]
    isometries = [u for u in units if (u * u - 1) % p == 0]

    unseen = set(units)
    orbits = []
    while unseen:
        x = min(unseen)
        orbit = {(u * x) % p for u in isometries}
        orbits.append(sorted(orbit))
        unseen -= orbit

    assert isometries == [1, 4]
    assert orbits == [[1, 4], [2, 3]]
    assert all(any((u * x) % p == 1 for u in units) for x in units)

    similitudes = {(u, (u * u) % p) for u in units}
    assert len(similitudes) == len(units)
    print("p=5 isometries:", isometries)
    print("isometry orbits on primitive labels:", orbits)
    print("Galois-similitude pairs (u, multiplier):", sorted(similitudes))


def exact_grade_primitive_homomorphism_check(bound: int = 4) -> None:
    # With p=(1,0), p o G is the first row of G.  A unimodular first row
    # always has gcd 1, so it cannot equal (u,0) for |u|>1.
    first_rows = set()
    for a, b, c, d in product(range(-bound, bound + 1), repeat=4):
        if abs(a * d - b * c) == 1:
            first_rows.add((a, b))
            assert gcd(abs(a), abs(b)) == 1
    assert (2, 0) not in first_rows
    assert (-2, 0) not in first_rows
    assert (1, 0) in first_rows and (-1, 0) in first_rows
    print("unimodular grade scalings found: only primitive rows; +/-2 excluded")


def residue_tail_counterexample(M: int = 5) -> None:
    for epsilon in (Fraction(1, 10), Fraction(1, 1000), Fraction(1, 10**6)):
        exact = {1: epsilon, 1 + M: Fraction(1, 1)}
        residue_one = sum(value for grade, value in exact.items() if grade % M == 1)
        assert residue_one == 1 + epsilon
        assert exact[1] == epsilon
        print(
            f"epsilon={epsilon}: H_1={residue_one}, exact C_1={exact[1]}, "
            f"ratio={float(exact[1] / residue_one):.3e}"
        )


def formal_vs_evaluated_check() -> None:
    # The nonzero rational polynomial 1-2q vanishes at q=1/2.
    coefficients = (Fraction(1), Fraction(-2))
    q0 = Fraction(1, 2)
    value = coefficients[0] + coefficients[1] * q0
    assert coefficients != (Fraction(0), Fraction(0))
    assert value == 0
    print("formal nonzero polynomial 1-2q evaluates to 0 at q=1/2")


if __name__ == "__main__":
    cyclic_quadratic_module_check()
    exact_grade_primitive_homomorphism_check()
    residue_tail_counterexample()
    formal_vs_evaluated_check()
    print("ALL_WEIL_GALOIS_PRIMITIVE_GRADE_CHECKS_PASS")
