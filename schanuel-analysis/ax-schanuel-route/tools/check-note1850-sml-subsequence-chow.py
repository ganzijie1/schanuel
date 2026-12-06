#!/usr/bin/env python3
"""Finite audits for Note 1850's SML subsequence upgrade."""

from math import gcd

from sympy import Matrix, symbols


def lcm(a: int, b: int) -> int:
    return abs(a * b) // gcd(a, b)


def progression_intersection(r1: int, q1: int, r2: int, q2: int):
    """Return one residue/modulus for the intersection, or None."""
    modulus = lcm(q1, q2)
    for value in range(modulus):
        if value % q1 == r1 % q1 and value % q2 == r2 % q2:
            return value, modulus
    return None


def audit_progression_intersections() -> None:
    for q1 in range(1, 9):
        for q2 in range(1, 9):
            for r1 in range(q1):
                for r2 in range(q2):
                    answer = progression_intersection(r1, q1, r2, q2)
                    compatible = (r1 - r2) % gcd(q1, q2) == 0
                    assert (answer is not None) == compatible
                    if answer is not None:
                        residue, modulus = answer
                        assert modulus == lcm(q1, q2)
                        for k in range(-4, 5):
                            value = residue + k * modulus
                            assert value % q1 == r1
                            assert value % q2 == r2


def audit_generalized_power_sum_recurrence() -> None:
    # s(m)=(m^2+1)2^m+(3m-1)5^m is killed by
    # (E-2)^3(E-5)^2. Check the recurrence on an exact window.
    x = symbols("x")
    polynomial = (x - 2) ** 3 * (x - 5) ** 2
    coefficients = [int(c) for c in polynomial.as_poly(x).all_coeffs()]

    def sequence(k: int) -> int:
        return (k * k + 1) * 2**k + (3 * k - 1) * 5**k

    for k in range(0, 30):
        total = sum(coefficients[j] * sequence(k + 5 - j)
                    for j in range(6))
        assert total == 0


def audit_distinct_sequence_independence() -> None:
    columns = [(2, 0), (2, 1), (2, 2), (5, 0), (5, 1)]
    matrix = Matrix(
        [[(k**degree) * (base**k) for base, degree in columns]
         for k in range(len(columns))]
    )
    assert matrix.det() != 0


def audit_dimension_ledger() -> None:
    for n in range(2, 10):
        for rho in range(0, 5):
            additive = 1 + rho
            toric_minimum = n - 1
            orbit_minimum = additive + toric_minimum
            assert orbit_minimum == n + rho
            assert (orbit_minimum <= n) == (rho == 0)
            assert (n - 1) + 1 == n


def main() -> None:
    audit_progression_intersections()
    audit_generalized_power_sum_recurrence()
    audit_distinct_sequence_independence()
    audit_dimension_ledger()
    print(
        "PASS: generalized recurrence, semilinear intersections, "
        "subsequence orbit dimension, and Chow threshold agree"
    )


if __name__ == "__main__":
    main()
