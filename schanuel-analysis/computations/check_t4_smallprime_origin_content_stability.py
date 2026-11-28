"""Exact checks for the small-prime origin-content stability audit."""

from math import ceil, factorial
from pathlib import Path
import itertools
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_confluent_barycentric_christoffel_recurrence import (  # noqa: E402
    determinantal_divisor,
    origin_matrix,
)
from check_t4_origin_content_increment_subcritical import (  # noqa: E402
    gamma_increment,
    valuation,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SMALLPRIME-ORIGIN-CONTENT-STABILITY-AUDIT.md"


def check_finite_difference_endpoint_block() -> None:
    for A, B, K in ((3, 4, 12), (4, 5, 15)):
        original = sp.Matrix(origin_matrix(A, B, K))
        q = A + 1
        for derivative in range(q):
            for level in range(B + 1):
                transformed = sp.zeros(K, 1)
                for node in range(level + 1):
                    coefficient = (-1) ** (level - node) * sp.binomial(level, node)
                    transformed += coefficient * original[:, node * q + derivative]
                expected = sp.zeros(K, 1)
                for degree in range(K):
                    if degree >= derivative + level:
                        expected[degree] = (
                            sp.factorial(degree)
                            // sp.factorial(degree - derivative)
                            * sp.factorial(level)
                            * sp.functions.combinatorial.numbers.stirling(
                                degree - derivative, level, kind=2
                            )
                        )
                assert transformed == expected
                if level == B:
                    assert all(int(value) % factorial(B) == 0 for value in transformed)


def check_padic_taylor_boundary_filtration() -> None:
    A, B, K, prime, exponent = 5, 6, 17, 2, 2
    q = A + 1
    distance = prime**exponent
    old_node = B - distance
    matrix = sp.Matrix(origin_matrix(A, B, K))

    # Columns c_s(old_node) are defined for all formal derivative orders
    # needed by Taylor's finite identity, not only for s<q.
    def formal_column(order: int, node: int) -> sp.Matrix:
        return sp.Matrix(
            [
                0
                if degree < order
                else factorial(degree) // factorial(degree - order) * node ** (degree - order)
                for degree in range(K)
            ]
        )

    for derivative in range(q):
        target = matrix[:, B * q + derivative]
        taylor = sp.zeros(K, 1)
        old_part = sp.zeros(K, 1)
        remainder = sp.zeros(K, 1)
        depths = []
        for shift in range(K - derivative):
            coefficient = sp.Rational(distance**shift, factorial(shift))
            term = coefficient * formal_column(derivative + shift, old_node)
            taylor += term
            if shift < q - derivative:
                old_part += term
            else:
                remainder += term
                depths.append(shift * exponent - valuation(factorial(shift), prime))
        assert taylor == target
        assert target - old_part == remainder
        if depths:
            depth = min(depths)
            assert all(value.q == 1 for value in remainder)
            assert all(int(value) % prime**depth == 0 for value in remainder)


def small_prime_part(number: int, bound: int) -> int:
    result = 1
    for prime, exponent in sp.factorint(number).items():
        if prime <= bound:
            result *= prime**exponent
    return result


def check_characteristic_increment_scan() -> None:
    shapes = 0
    high_shapes = 0
    high_failures = 0
    low_small_prime_shapes = 0
    first_low_failure = None
    for A in range(1, 10):
        q = A + 1
        for B in range(2, 7):
            upper = min(25, q * B - 1)
            for T in range(1, upper + 1):
                gamma = gamma_increment(A, B, T)
                has_small_prime = small_prime_part(gamma, B) != 1
                shapes += 1
                if q >= 2 * ceil(T / B):
                    high_shapes += 1
                    high_failures += int(has_small_prime)
                elif has_small_prime:
                    low_small_prime_shapes += 1
                    if first_low_failure is None:
                        first_low_failure = (A, B, T, gamma)
    assert shapes == 814
    assert high_shapes == 495
    assert high_failures == 0
    assert low_small_prime_shapes == 87
    assert first_low_failure == (1, 4, 7, 9)


def check_half_rank_prefix_scan() -> None:
    prefixes = 0
    local_equalities = 0
    for A in range(1, 10):
        q = A + 1
        for B in range(2, 7):
            upper = min(25, q * B // 2 + 1)
            for rank in range(1, upper + 1):
                old = determinantal_divisor(A, B - 1, rank)
                augmented = determinantal_divisor(A, B, rank)
                prefixes += 1
                for prime in sp.primerange(2, B + 1):
                    assert valuation(old, prime) == valuation(augmented, prime)
                    local_equalities += 1
    assert prefixes == 571
    assert local_equalities == 1382


def check_stability_does_not_extend_indefinitely() -> None:
    A, B, rank, prime = 1, 4, 8, 3
    old = determinantal_divisor(A, B - 1, rank)
    augmented = determinantal_divisor(A, B, rank)
    assert valuation(old, prime) == 4
    assert valuation(augmented, prime) == 2


def bounded_compositions(total: int, parts: int, bound: int):
    if parts == 1:
        if total <= bound:
            yield (total,)
        return
    lower = max(0, total - bound * (parts - 1))
    for first in range(lower, min(bound, total) + 1):
        for tail in bounded_compositions(total - first, parts - 1, bound):
            yield (first,) + tail


def initial_segment_load(loads, prime: int) -> int:
    value = sum(
        valuation(factorial(order), prime)
        for load in loads
        for order in range(load)
    )
    for left, right in itertools.combinations(range(len(loads)), 2):
        value += loads[left] * loads[right] * valuation(right - left, prime)
    return value


def check_false_initial_derivative_load_formula() -> None:
    A, B, T, prime = 5, 5, 13, 2
    actual = valuation(determinantal_divisor(A, B, T), prime)
    model = min(
        initial_segment_load(loads, prime)
        for loads in bounded_compositions(T, B + 1, A + 1)
    )
    assert actual == 21
    assert model == 22


def check_threshold_counterexample() -> None:
    A, B, T = 5, 5, 20
    assert A + 1 == sp.Rational(3, 2) * ceil(T / B)
    gamma = gamma_increment(A, B, T)
    assert gamma == 3
    assert small_prime_part(gamma, B) == 3


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FINITE_DIFFERENCE_ENDPOINT_BLOCK:                  PROVED",
        "PADIC_TAYLOR_BOUNDARY_FILTRATION:                  PROVED",
        "SMALL_PRIME_HALF_RANK_STABILITY:                   FALSE",
        "INITIAL_DERIVATIVE_LOAD_FORMULA:                   FALSE",
        "SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL:            NOT_PROVED",
        "ORIGIN_CONTENT_INCREMENT_SUBCRITICAL:              NOT_PROVED",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_finite_difference_endpoint_block()
    check_padic_taylor_boundary_filtration()
    check_characteristic_increment_scan()
    check_half_rank_prefix_scan()
    check_stability_does_not_extend_indefinitely()
    check_false_initial_derivative_load_formula()
    check_threshold_counterexample()
    check_report_contract()
    print("T4_SMALLPRIME_ORIGIN_CONTENT_STABILITY=PASS")
    print("FINITE_DIFFERENCE_ENDPOINT_BLOCK=PROVED")
    print("PADIC_TAYLOR_BOUNDARY_FILTRATION=PROVED")
    print("SMALL_PRIME_HALF_RANK_STABILITY=FALSE")
    print("INITIAL_DERIVATIVE_LOAD_FORMULA=FALSE")
    print("SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL=NOT_PROVED")
    print("ORIGIN_CONTENT_INCREMENT_SUBCRITICAL=NOT_PROVED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
