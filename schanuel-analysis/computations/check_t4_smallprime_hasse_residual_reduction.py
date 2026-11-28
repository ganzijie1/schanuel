"""Exact checks for the small-prime Hasse-residual reduction audit."""

from fractions import Fraction
from math import ceil, comb, factorial, log
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SMALLPRIME-HASSE-RESIDUAL-REDUCTION-AUDIT.md"


def valuation(number: int, prime: int) -> int:
    value = abs(int(number))
    result = 0
    while value and value % prime == 0:
        result += 1
        value //= prime
    return result


def jet_matrix(A: int, B: int, rank: int, ordinary: bool) -> list[list[int]]:
    return [
        [
            0
            if derivative > degree
            else comb(degree, derivative)
            * (factorial(derivative) if ordinary else 1)
            * node ** (degree - derivative)
            for node in range(B + 1)
            for derivative in range(A + 1)
        ]
        for degree in range(rank)
    ]


def local_determinantal_exponent(
    A: int, B: int, rank: int, prime: int, ordinary: bool
) -> int:
    smith = fmpz_mat(jet_matrix(A, B, rank, ordinary)).snf()
    factors = [abs(int(smith[index, index])) for index in range(rank)]
    assert all(factors)
    return sum(valuation(factor, prime) for factor in factors)


def characteristic_exponent(
    A: int, B: int, T: int, prime: int, ordinary: bool
) -> int:
    return local_determinantal_exponent(
        A, B, T + 1, prime, ordinary
    ) - local_determinantal_exponent(A, B, T, prime, ordinary)


def endpoint_gain(A: int, B: int, T: int, prime: int, ordinary: bool) -> int:
    old = characteristic_exponent(A, B - 1, T, prime, ordinary)
    augmented = characteristic_exponent(A, B, T, prime, ordinary)
    assert old >= augmented
    return old - augmented


def check_column_conversion() -> None:
    A, B, rank = 5, 4, 13
    hasse = jet_matrix(A, B, rank, ordinary=False)
    ordinary = jet_matrix(A, B, rank, ordinary=True)
    for row in range(rank):
        for node in range(B + 1):
            for derivative in range(A + 1):
                column = node * (A + 1) + derivative
                assert ordinary[row][column] == (
                    factorial(derivative) * hasse[row][column]
                )


def check_characteristic_error_bound() -> None:
    samples = (
        (5, 5, 13, 2),
        (5, 5, 20, 3),
        (11, 8, 47, 3),
        (7, 6, 21, 5),
        (4, 5, 12, 7),
    )
    for A, B, T, prime in samples:
        errors = []
        for endpoint in (B - 1, B):
            ordinary = characteristic_exponent(A, endpoint, T, prime, True)
            hasse = characteristic_exponent(A, endpoint, T, prime, False)
            error = ordinary - hasse
            assert 0 <= error <= valuation(factorial(A), prime)
            errors.append(error)
        ordinary_gain = endpoint_gain(A, B, T, prime, True)
        hasse_gain = endpoint_gain(A, B, T, prime, False)
        assert ordinary_gain == hasse_gain + errors[0] - errors[1]
        assert ordinary_gain <= hasse_gain + valuation(factorial(A), prime)
        if prime > A:
            assert errors == [0, 0]
            assert ordinary_gain == hasse_gain


def check_hasse_counterexample() -> None:
    A, B, T, prime = 11, 8, 47, 3
    data = tuple(
        local_determinantal_exponent(A, endpoint, rank, prime, False)
        for rank in (T, T + 1)
        for endpoint in (B - 1, B)
    )
    assert data == (37, 37, 43, 42)
    gain = endpoint_gain(A, B, T, prime, False)
    baseline = valuation(factorial(T // B) // factorial(T // (B + 1)), prime)
    assert gain == 1
    assert baseline == 0
    assert max(0, gain - baseline) == 1


def bounded_compositions(total: int, parts: int, bound: int):
    if parts == 1:
        if total <= bound:
            yield (total,)
        return
    lower = max(0, total - bound * (parts - 1))
    for first in range(lower, min(bound, total) + 1):
        for tail in bounded_compositions(total - first, parts - 1, bound):
            yield (first,) + tail


def initial_hasse_load(loads: tuple[int, ...], prime: int) -> int:
    return sum(
        loads[left] * loads[right] * valuation(right - left, prime)
        for left in range(len(loads))
        for right in range(left + 1, len(loads))
    )


def check_false_hasse_initial_load_formula() -> None:
    A, B, rank, prime = 5, 5, 13, 2
    actual = local_determinantal_exponent(A, B, rank, prime, ordinary=False)
    candidates = [
        (initial_hasse_load(loads, prime), loads)
        for loads in bounded_compositions(rank, B + 1, A + 1)
    ]
    model, loads = min(candidates)
    assert len(candidates) == 5796
    assert actual == 2
    assert model == 6
    assert loads == (0, 0, 0, 1, 6, 6)


def multiply(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for left_degree, left_coefficient in enumerate(left):
        for right_degree, right_coefficient in enumerate(right):
            result[left_degree + right_degree] += (
                left_coefficient * right_coefficient
            )
    return result


def hasse_value(coefficients: list[int], node: int, order: int) -> int:
    return sum(
        coefficient * comb(degree, order) * node ** (degree - order)
        for degree, coefficient in enumerate(coefficients)
        if degree >= order
    )


def check_null_ideal_threshold_certificate() -> None:
    coefficients = [1]
    for _ in range(6):
        coefficients = multiply(coefficients, [0, -1, 1])
    assert len(coefficients) == 13
    assert coefficients[-1] == 1

    finite_valuations = []
    for node in range(6):
        for order in range(6):
            value = hasse_value(coefficients, node, order)
            assert value % 4 == 0
            if value:
                finite_valuations.append(valuation(value, 2))
    assert min(finite_valuations) == 2

    # The adjacent Smith exponent is the fixed-divisor exponent at degree 12.
    assert characteristic_exponent(5, 5, 12, 2, ordinary=False) == 2


def check_shallow_residue_tree_stability() -> None:
    samples = (
        (2, 4, 6, 2),
        (5, 6, 12, 3),
        (5, 5, 8, 2),
        (5, 5, 12, 2),
    )
    for A, B, T, prime in samples:
        depth = 0
        power = prime
        while power <= B:
            depth += 1
            power *= prime
        old = characteristic_exponent(A, B - 1, T, prime, ordinary=False)
        assert old <= depth
        assert endpoint_gain(A, B, T, prime, ordinary=False) == 0


def check_selected_residue_certificates() -> None:
    samples = (
        (11, 8, 47, 3, 1),
        (13, 8, 56, 3, 1),
        (14, 8, 56, 3, 1),
        (14, 9, 63, 3, 2),
    )
    for A, B, T, prime, expected_residue in samples:
        gain = endpoint_gain(A, B, T, prime, False)
        baseline = valuation(
            factorial(T // B) // factorial(T // (B + 1)), prime
        )
        residue = max(0, gain - baseline)
        assert residue == expected_residue
        assert residue <= ceil(log(max(2, T), prime))
        assert residue <= valuation(factorial(A), prime)


def check_large_prime_hasse_units() -> None:
    # These samples include p<=A and p>A.  The proof in the report is the
    # prefix-unit confluent Newton minor; this is its exact Smith check.
    for A, B, T, prime in (
        (8, 4, 24, 5),
        (8, 4, 24, 7),
        (4, 3, 11, 5),
        (11, 8, 47, 13),
    ):
        assert prime > B
        for endpoint in (B - 1, B):
            for rank in (T, T + 1):
                assert (
                    local_determinantal_exponent(
                        A, endpoint, rank, prime, ordinary=False
                    )
                    == 0
                )


def check_active_scale_exponents() -> None:
    # A log A / T = N^(-3/20) log N and B log T / T has exponent -3/4.
    a_exponent = Fraction(6, 5)
    b_exponent = Fraction(3, 5)
    t_exponent = Fraction(27, 20)
    assert a_exponent < t_exponent
    assert b_exponent < t_exponent
    assert t_exponent - a_exponent == Fraction(3, 20)
    assert t_exponent - b_exponent == Fraction(3, 4)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ORDINARY_TO_HASSE_CHARACTERISTIC_ERROR:             PROVED",
        "ORDINARY_TO_HASSE_ENDPOINT_ERROR:                   PROVED",
        "SMALLPRIME_REDUCTION_TO_HASSE_RESIDUAL:             PROVED",
        "HASSE_LARGE_PRIME_RESIDUE_VANISHING:                PROVED",
        "HASSE_SHALLOW_RESIDUE_TREE_STABILITY:                PROVED",
        "HASSE_INITIAL_DERIVATIVE_LOAD_FORMULA:               FALSE",
        "HASSE_RESIDUAL_LOG_DEPTH_BOUND:                     OPEN",
        "HASSE_RESIDUAL_FACTORIAL_BOUND:                     OPEN",
        "SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL:             OPEN",
        "ORIGIN_CONTENT_INCREMENT_SUBCRITICAL:               NOT_PROVED",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_column_conversion()
    check_characteristic_error_bound()
    check_hasse_counterexample()
    check_false_hasse_initial_load_formula()
    check_null_ideal_threshold_certificate()
    check_shallow_residue_tree_stability()
    check_selected_residue_certificates()
    check_large_prime_hasse_units()
    check_active_scale_exponents()
    check_report_contract()
    print("T4_SMALLPRIME_HASSE_RESIDUAL_REDUCTION=PASS")
    print("ORDINARY_TO_HASSE_CHARACTERISTIC_ERROR=PROVED")
    print("ORDINARY_TO_HASSE_ENDPOINT_ERROR=PROVED")
    print("SMALLPRIME_REDUCTION_TO_HASSE_RESIDUAL=PROVED")
    print("HASSE_LARGE_PRIME_RESIDUE_VANISHING=PROVED")
    print("HASSE_SHALLOW_RESIDUE_TREE_STABILITY=PROVED")
    print("HASSE_INITIAL_DERIVATIVE_LOAD_FORMULA=FALSE")
    print("HASSE_RESIDUAL_LOG_DEPTH_BOUND=OPEN")
    print("HASSE_RESIDUAL_FACTORIAL_BOUND=OPEN")
    print("SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL=OPEN")
    print("ORIGIN_CONTENT_INCREMENT_SUBCRITICAL=NOT_PROVED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
