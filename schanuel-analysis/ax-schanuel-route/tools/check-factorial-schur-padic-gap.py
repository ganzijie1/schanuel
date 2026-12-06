#!/usr/bin/env python3
"""Exact/DVR audit of the factorial-Schur p-adic gap in Note 1433."""

from math import comb, factorial, log

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def pairs_and_degrees(degree: int):
    radix = degree + 1
    pairs = sorted(
        ((i, j) for i in range(degree + 1) for j in range(degree + 1 - i)),
        key=lambda pair: pair[0] * radix + pair[1],
    )
    return pairs, [i * radix + j for i, j in pairs]


def falling_derivative(k: int, order: int, node: int) -> int:
    coefficients = [1] + [0] * order
    for root in range(k):
        shift = node - root
        for index in range(order, 0, -1):
            coefficients[index] = (shift * coefficients[index]
                                   + coefficients[index - 1])
        coefficients[0] *= shift
    return coefficients[order] * factorial(order)


def integer_matrix(degree: int):
    pairs, degrees = pairs_and_degrees(degree)
    return [[falling_derivative(k, order, node) for order, node in pairs]
            for k in degrees]


def factorial_valuation(number: int, prime: int) -> int:
    value = 0
    while number:
        number //= prime
        value += number
    return value


def integer_valuation(number: int, prime: int, cap: int = 10**9) -> int:
    if number == 0:
        return cap
    value = 0
    while number % prime == 0:
        number //= prime
        value += 1
    return value


def k_v_exponents(degree: int, prime: int) -> tuple[int, int]:
    _, degrees = pairs_and_degrees(degree)
    k_exp = sum(factorial_valuation(k, prime) for k in degrees)

    v_exp = 0
    for node in range(degree + 1):
        for order in range(degree - node + 1):
            v_exp += factorial_valuation(order, prime)
    for left in range(degree + 1):
        for right in range(left + 1, degree + 1):
            multiplicity = (degree - left + 1) * (degree - right + 1)
            v_exp += multiplicity * integer_valuation(right - left, prime)
    return k_exp, v_exp


def determinant_valuation(matrix: list[list[int]], prime: int,
                          precision: int) -> tuple[int, bool]:
    """DVR elimination; bool says the returned valuation is exact."""
    modulus = prime ** precision
    active = [[entry % modulus for entry in row] for row in matrix]
    total = 0

    while active:
        size = len(active)
        minimum = min(integer_valuation(entry, prime, precision)
                      for row in active for entry in row)
        if minimum >= precision:
            return total + size * precision, False

        if minimum:
            divisor = prime ** minimum
            active = [[entry // divisor for entry in row] for row in active]
            precision -= minimum
            modulus = prime ** precision
            total += size * minimum

        pivot = next((
            (row, column)
            for row, values in enumerate(active)
            for column, entry in enumerate(values)
            if entry % prime
        ))
        pivot_row, pivot_column = pivot
        active[0], active[pivot_row] = active[pivot_row], active[0]
        for row in active:
            row[0], row[pivot_column] = row[pivot_column], row[0]

        inverse = pow(active[0][0], -1, modulus)
        schur = []
        for row in range(1, size):
            multiple = active[row][0] * inverse % modulus
            schur.append([
                (active[row][column] - multiple * active[0][column]) % modulus
                for column in range(1, size)
            ])
        active = schur

    return total, True


def prime_list(limit: int) -> list[int]:
    return list(sp.primerange(2, limit + 1))


EXPECTED_CANCEL = {
    1: {},
    2: {},
    3: {2: 2, 3: 1},
    4: {2: 8, 3: 4},
    5: {2: 26, 3: 10, 5: 4},
    6: {2: 44, 3: 20, 5: 9},
    7: {2: 84, 3: 36, 5: 15, 7: 9},
    8: {2: 157, 3: 63, 5: 31, 7: 17, 19: 1},
}

EXPECTED_LOGS = {
    1: (0.693, 0.693),
    2: (9.470, 9.470),
    3: (45.226, 42.741),
    4: (140.485, 130.546),
    5: (342.885, 307.439),
    6: (716.328, 649.372),
    7: (1341.913, 1202.484),
    8: (2318.722, 2054.768),
}


def audit_degree(degree: int):
    matrix = integer_matrix(degree)
    primes = prime_list(degree * (degree + 1))
    q_exponents = {}
    cancellations = {}
    gaps = {}

    for prime in primes:
        k_exp, v_exp = k_v_exponents(degree, prime)
        q_exp = k_exp - v_exp
        if q_exp <= 0:
            continue
        q_exponents[prime] = q_exp
        det_exp, exact = determinant_valuation(matrix, prime, k_exp + 1)
        psi_exp = max(0, det_exp - v_exp)
        useful = min(psi_exp, q_exp)
        if useful:
            cancellations[prime] = useful
        if q_exp > useful:
            gaps[prime] = q_exp - useful
        if not exact:
            assert useful == q_exp

    log_q = sum(exponent * log(prime) for prime, exponent in q_exponents.items())
    log_denominator = sum(exponent * log(prime) for prime, exponent in gaps.items())
    return matrix, cancellations, gaps, log_q, log_denominator


def main() -> None:
    exact_psi = {
        1: 1,
        2: 11,
        3: 2030316,
        4: 3133816074126304918272,
    }

    rows = []
    for degree in range(1, 9):
        matrix, cancellations, gaps, log_q, log_denominator = audit_degree(degree)
        assert cancellations == EXPECTED_CANCEL[degree]
        expected_q, expected_denominator = EXPECTED_LOGS[degree]
        assert abs(log_q - expected_q) < 0.001
        assert abs(log_denominator - expected_denominator) < 0.001

        if degree <= 6:
            size = len(matrix)
            determinant = int(DomainMatrix.from_list_sympy(
                size, size, matrix
            ).det())
            v_factor = 1
            for node in range(degree + 1):
                multiplicity = degree - node + 1
                for order in range(multiplicity):
                    v_factor *= factorial(order)
            for left in range(degree + 1):
                for right in range(left + 1, degree + 1):
                    v_factor *= (right - left) ** (
                        (degree - left + 1) * (degree - right + 1)
                    )
            assert abs(determinant) % v_factor == 0
            psi = abs(determinant) // v_factor
            if degree in exact_psi:
                assert psi == exact_psi[degree]
            for prime, useful in cancellations.items():
                assert min(integer_valuation(psi, prime),
                           k_v_exponents(degree, prime)[0]
                           - k_v_exponents(degree, prime)[1]) == useful

        if degree >= 2:
            quartic = log_denominator / (degree ** 4 * log(degree))
            cubic = log_denominator / (degree ** 3 * log(degree))
            rows.append((degree, quartic, cubic))

    # In the computed range the cubic normalization does not stabilize;
    # this is an experimental assertion, not an asymptotic theorem.
    assert rows[-1][2] > rows[1][2]
    assert EXPECTED_LOGS[8][1] / EXPECTED_LOGS[8][0] > 0.88

    print("Factorial-Schur p-adic gap checks passed:")
    print("  - exact determinants validate DVR valuations through D=6")
    print("  - every reduced denominator exponent is computed through D=8")
    print("  - at D=8 more than 88% of log(K/V) remains")
    print("  - finite data do not exhibit a cubic-logarithmic collapse")


if __name__ == "__main__":
    main()
