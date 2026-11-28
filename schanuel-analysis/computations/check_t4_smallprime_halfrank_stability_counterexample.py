"""Exact certificate refuting small-prime half-rank stability."""

from math import ceil, factorial
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SMALLPRIME-HALFRANK-STABILITY-COUNTEREXAMPLE-AUDIT.md"


def valuation(number: int, prime: int) -> int | None:
    """Return v_p(number), with None representing v_p(0)=infinity."""
    value = abs(int(number))
    if value == 0:
        return None
    result = 0
    while value % prime == 0:
        result += 1
        value //= prime
    return result


def multiply(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def product_certificate() -> list[int]:
    multiplicities = (6, 3, 12, 4, 7, 3, 6, 6)
    coefficients = [1]
    for node, multiplicity in enumerate(multiplicities):
        for _ in range(multiplicity):
            coefficients = multiply(coefficients, [-node, 1])
    assert sum(multiplicities) == 47
    assert len(coefficients) == 48
    assert coefficients[-1] == 1
    return coefficients


def derivative_value(coefficients: list[int], node: int, order: int) -> int:
    return sum(
        coefficients[degree]
        * factorial(degree)
        // factorial(degree - order)
        * node ** (degree - order)
        for degree in range(order, len(coefficients))
    )


def origin_matrix(A: int, B: int, rank: int) -> list[list[int]]:
    return [
        [
            0
            if derivative > degree
            else factorial(degree)
            // factorial(degree - derivative)
            * node ** (degree - derivative)
            for node in range(B + 1)
            for derivative in range(A + 1)
        ]
        for degree in range(rank)
    ]


def smith_factors(A: int, B: int, rank: int) -> list[int]:
    smith = fmpz_mat(origin_matrix(A, B, rank)).snf()
    factors = [abs(int(smith[i, i])) for i in range(rank)]
    assert all(factors)
    return factors


def determinantal_divisor(A: int, B: int, rank: int) -> int:
    result = 1
    for factor in smith_factors(A, B, rank):
        result *= factor
    return result


def check_product_polynomial_certificate() -> None:
    coefficients = product_certificate()
    prime = 3
    derivative_count = 12

    old_minima = []
    for node in range(8):
        values = [
            derivative_value(coefficients, node, order)
            for order in range(derivative_count)
        ]
        finite_valuations = [
            exponent
            for value in values
            if (exponent := valuation(value, prime)) is not None
        ]
        old_minima.append(min(finite_valuations) if finite_valuations else None)
        assert all(value % prime**10 == 0 for value in values)
    assert old_minima == [10, 10, None, 10, 10, 10, 10, 10]

    endpoint_values = [
        derivative_value(coefficients, 8, order)
        for order in range(derivative_count)
    ]
    endpoint_valuations = [valuation(value, prime) for value in endpoint_values]
    assert endpoint_valuations == [15, 16, 14, 14, 13, 13, 11, 12, 13, 10, 12, 9]
    assert endpoint_values[11] % prime**9 == 0
    assert endpoint_values[11] % prime**10 != 0


def check_exact_smith_and_increment() -> None:
    A, B, T, prime = 11, 8, 47, 3
    assert A + 1 == 2 * ceil(T / B)
    assert T + 1 <= (A + 1) * B // 2 + 1

    local_data = {}
    divisors = {}
    for rank in (T, T + 1):
        for endpoint in (B - 1, B):
            factors = smith_factors(A, endpoint, rank)
            exponents = [valuation(factor, prime) for factor in factors]
            assert all(exponent is not None for exponent in exponents)
            local_data[endpoint, rank] = (
                sum(int(exponent) for exponent in exponents),
                tuple(int(exponent) for exponent in exponents[-8:]),
            )
            result = 1
            for factor in factors:
                result *= factor
            divisors[endpoint, rank] = result

    assert local_data[B - 1, T] == (144, (7, 7, 7, 8, 8, 8, 9, 9))
    assert local_data[B, T] == (144, (7, 7, 7, 8, 8, 8, 9, 9))
    assert local_data[B - 1, T + 1] == (154, (7, 7, 8, 8, 8, 9, 9, 10))
    assert local_data[B, T + 1] == (153, (7, 7, 8, 8, 8, 9, 9, 9))

    old_increment = divisors[B - 1, T + 1] // divisors[B - 1, T]
    new_increment = divisors[B, T + 1] // divisors[B, T]
    assert old_increment % new_increment == 0
    gamma = old_increment // new_increment
    assert gamma == 3
    assert factorial(T // B) // factorial(T // (B + 1)) == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "DUAL_JET_LATTICE_DETERMINANTAL_DIVISOR_IDENTITY:    PROVED",
        "EXPLICIT_PRODUCT_POLYNOMIAL_CERTIFICATE:            PROVED",
        "SMALL_PRIME_HALF_RANK_STABILITY:                    FALSE",
        "SMALL_PRIME_ZERO_INCREMENT_HIGH_MULTIPLICITY:       FALSE",
        "HIGH_MULTIPLICITY_FACTORIAL_QUOTIENT_DIVISIBILITY:  FALSE",
        "SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL:             OPEN",
        "ORIGIN_CONTENT_INCREMENT_SUBCRITICAL:               NOT_PROVED",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_product_polynomial_certificate()
    check_exact_smith_and_increment()
    check_report_contract()
    print("T4_SMALLPRIME_HALFRANK_STABILITY_COUNTEREXAMPLE=PASS")
    print("DUAL_JET_LATTICE_DETERMINANTAL_DIVISOR_IDENTITY=PROVED")
    print("EXPLICIT_PRODUCT_POLYNOMIAL_CERTIFICATE=PROVED")
    print("SMALL_PRIME_HALF_RANK_STABILITY=FALSE")
    print("SMALL_PRIME_ZERO_INCREMENT_HIGH_MULTIPLICITY=FALSE")
    print("HIGH_MULTIPLICITY_FACTORIAL_QUOTIENT_DIVISIBILITY=FALSE")
    print("SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL=OPEN")
    print("ORIGIN_CONTENT_INCREMENT_SUBCRITICAL=NOT_PROVED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
