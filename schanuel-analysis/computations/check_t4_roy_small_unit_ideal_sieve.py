#!/usr/bin/env python3
"""Exact low-memory checks for the Roy-small unit-ideal sieve audit."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ROY-SMALL-UNIT-IDEAL-SIEVE-AUDIT.md"


def operator_matrix(a_degree: int, depth: int, node: int = 3) -> list[list[int]]:
    rows: list[list[int]] = []
    for h in range(depth):
        for d in range(a_degree + 1):
            row = []
            for j in range(depth):
                for i in range(a_degree + 1):
                    k = i - d
                    if 0 <= k <= h:
                        value = (
                            node**j
                            * sp.binomial(h, k)
                            * sp.factorial(i)
                            // sp.factorial(d)
                            * j ** (h - k)
                        )
                    else:
                        value = 0
                    row.append(int(value))
            rows.append(row)
    return rows


def matvec_mod(rows: list[list[int]], vector: tuple[int, ...], prime: int) -> tuple[int, ...]:
    return tuple(
        sum(entry * vector[column] for column, entry in enumerate(row)) % prime
        for row in rows
    )


def trim(poly: list[int], prime: int) -> list[int]:
    result = [value % prime for value in poly]
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def remainder(left: list[int], right: list[int], prime: int) -> list[int]:
    left = trim(left, prime)
    right = trim(right, prime)
    inverse = pow(right[-1], -1, prime)
    while left != [0] and len(left) >= len(right):
        shift = len(left) - len(right)
        factor = left[-1] * inverse % prime
        for index, value in enumerate(right):
            left[index + shift] = (left[index + shift] - factor * value) % prime
        left = trim(left, prime)
    return left


def polynomial_gcd(left: list[int], right: list[int], prime: int) -> list[int]:
    while trim(right, prime) != [0]:
        left, right = right, remainder(left, right, prime)
    left = trim(left, prime)
    if left == [0]:
        return left
    inverse = pow(left[-1], -1, prime)
    return [(value * inverse) % prime for value in left]


def locally_good(output: tuple[int, ...], a_degree: int, depth: int, prime: int) -> bool:
    common = [0]
    width = a_degree + 1
    for h in range(depth):
        common = polynomial_gcd(
            common, list(output[h * width : (h + 1) * width]), prime
        )
    return common == [1]


def local_counts() -> None:
    a_degree, depth = 1, 3
    rows = operator_matrix(a_degree, depth)

    # The j=0 input p_0(V)=V gives (V,1,0,...) integrally, hence a unit
    # tuple modulo every prime, including singular Smith primes.
    witness = (0, 1, 0, 0, 0, 0)
    integral_output = tuple(
        sum(entry * witness[column] for column, entry in enumerate(row))
        for row in rows
    )
    assert integral_output == (0, 1, 1, 0, 0, 0)

    expected = {
        2: (16, 13, 52, 64),
        3: (9, 8, 648, 729),
        5: (15625, 15004, 15004, 15625),
        7: (117649, 115254, 115254, 117649),
    }
    for prime, target in expected.items():
        outputs: set[tuple[int, ...]] = set()
        good_outputs: set[tuple[int, ...]] = set()
        good_inputs = 0
        total_inputs = prime ** len(rows[0])
        for vector in product(range(prime), repeat=len(rows[0])):
            output = matvec_mod(rows, vector, prime)
            outputs.add(output)
            if locally_good(output, a_degree, depth, prime):
                good_outputs.add(output)
                good_inputs += 1
        assert (len(outputs), len(good_outputs), good_inputs, total_inputs) == target

        if prime in (5, 7):
            bad_formula = prime * (prime**depth - 1) + 1
            assert total_inputs - good_inputs == bad_formula


def prime_divisors(integer: int) -> list[int]:
    integer = abs(integer)
    divisors = []
    candidate = 2
    while candidate * candidate <= integer:
        if integer % candidate == 0:
            divisors.append(candidate)
            while integer % candidate == 0:
                integer //= candidate
        candidate += 1
    if integer > 1:
        divisors.append(integer)
    return divisors


def linear_tuple_is_unit(output: tuple[int, ...], depth: int) -> bool:
    pairs = [(output[2 * h], output[2 * h + 1]) for h in range(depth)]
    determinants = [
        a * d - b * c
        for index, (a, b) in enumerate(pairs)
        for c, d in pairs[index + 1 :]
    ]
    determinant_gcd = 0
    for value in determinants:
        determinant_gcd = gcd(determinant_gcd, abs(value))

    if determinant_gcd == 0:
        if not all(slope == 0 for _, slope in pairs):
            return False
        constant_gcd = 0
        for constant, _ in pairs:
            constant_gcd = gcd(constant_gcd, abs(constant))
        return constant_gcd == 1

    for prime in prime_divisors(determinant_gcd):
        if any(
            all((constant + slope * value) % prime == 0 for constant, slope in pairs)
            for value in range(prime)
        ):
            return False
    return True


def integer_box_counts() -> None:
    rows = operator_matrix(1, 3)
    for radius, expected_good in ((1, 484), (2, 11002)):
        good = 0
        for vector in product(range(-radius, radius + 1), repeat=6):
            output = tuple(
                sum(entry * vector[column] for column, entry in enumerate(row))
                for row in rows
            )
            good += int(linear_tuple_is_unit(output, 3))
        assert good == expected_good


def adversarial_lattice_check() -> None:
    rows = operator_matrix(1, 3)
    evaluation_rows = sp.Matrix([rows[0], rows[2], rows[4]])
    rank_mod_five = (
        sp.polys.matrices.DomainMatrix.from_Matrix(evaluation_rows)
        .convert_to(sp.GF(5))
        .rank()
    )
    assert rank_mod_five == 3

    points = []
    for vector in product(range(-2, 3), repeat=6):
        values = evaluation_rows * sp.Matrix(vector)
        if all(int(value) % 5 == 0 for value in values):
            points.append(vector)
    assert len(points) == 5 ** (6 - 3) == 125
    assert sp.Matrix(points).rank() == 6

    for vector in points:
        output = matvec_mod(rows, vector, 5)
        assert all(output[2 * h] == 0 for h in range(3))
        assert not locally_good(output, 1, 3, 5)


def parameter_checks() -> None:
    rho = Fraction(33, 50)
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    assert 2 * u - 1 == Fraction(17, 10) > rho
    assert t0 + t1 == Fraction(9, 5) < 2 * u == Fraction(27, 10)
    assert t0 + 1 == Fraction(11, 5)


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "GOOD_PRIME_OUTPUT_EQUIDISTRIBUTION_FOR_FULL_BOX: PROVED",
        "GOOD_PRIME_LOCAL_BAD_BOUND: O(p^(1-H))",
        "LOCAL_EULER_TAIL_CONVERGES_FOR_H_GE_3: PROVED",
        "FULL_OPERATOR_LOCAL_ADMISSIBILITY_ALL_PRIMES: PROVED",
        "ROY_SHORT_RATIONAL_COMMON_FACTOR_AVOIDANCE: OPEN",
        "ROY_SHORT_MOD_P_EQUIDISTRIBUTION: OPEN",
        "ROY_SHORT_SQUAREFREE_MODULUS_EQUIDISTRIBUTION: OPEN",
        "ROY_SHORT_LARGE_PRIME_EKEDAHL_TAIL: OPEN",
        "AFFINE_SPAN_DIMENSION_IMPLIES_LOCAL_ADMISSIBILITY: FALSE",
        "FIXED_SCHEME_EKEDAHL_UNIFORMLY_APPLIES_TO_GROWING_A_H: FALSE",
        "DELTA_Q_EQUALS_ONE_BY_CURRENT_SIEVE: NOT PROVED",
        "MINIMAL_NEW_THEOREM: RoySmallEkedahlEquidistribution",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not read, cited, mined, or used",
    ):
        assert token in text, token


def main() -> None:
    local_counts()
    integer_box_counts()
    adversarial_lattice_check()
    parameter_checks()
    report_contract()
    print("good-prime local formula p=5,7: verified")
    print("singular-prime image counts p=2,3: verified")
    print("integer full-box unit counts: 484/729 and 11002/15625")
    print("bad mod-5 lattice: 125 points, full Q-rank 6")
    print("rational-factor codimension H is below current short codimension")
    print("T4_ROY_SMALL_UNIT_IDEAL_SIEVE_AUDIT: PASS")


if __name__ == "__main__":
    main()
