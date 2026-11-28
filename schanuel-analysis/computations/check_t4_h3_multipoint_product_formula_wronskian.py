"""Exact checks for the multipoint product-formula Wronskian no-go."""

from fractions import Fraction
from math import factorial, log, prod
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-MULTIPOINT-PRODUCT-FORMULA-WRONSKIAN-NOGO.md"


def falling(n: int, r: int) -> int:
    return prod(range(n - r + 1, n + 1)) if r else 1


def determinant(matrix: list[list[int]]) -> int:
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(
        (-1) ** j
        * matrix[0][j]
        * determinant([row[:j] + row[j + 1 :] for row in matrix[1:]])
        for j in range(len(matrix))
    )


def vandermonde(values: list[int]) -> int:
    return prod(
        values[j] - values[i]
        for i in range(len(values))
        for j in range(i + 1, len(values))
    )


def valuation_integer(n: int, p: int) -> int:
    n = abs(n)
    value = 0
    while n and n % p == 0:
        value += 1
        n //= p
    return value


def valuation(q: Fraction, p: int) -> int:
    return valuation_integer(q.numerator, p) - valuation_integer(q.denominator, p)


def rational_height(q: Fraction) -> float:
    return log(max(abs(q.numerator), q.denominator))


def check_wronskian_formula() -> None:
    for rank in range(2, 7):
        offsets = [j * j + 2 * j for j in range(rank)]
        staircase = rank * (rank - 1) // 2
        for shift in (0, 1, 7, 31):
            exponents = [shift + a for a in offsets]
            leading = [
                [falling(exponent, derivative) for exponent in exponents]
                for derivative in range(rank)
            ]
            coefficient = determinant(leading)
            assert coefficient == vandermonde(offsets) != 0
            order = sum(exponents) - staircase
            assert order == rank * shift + sum(offsets) - staircase


def check_two_prime_ledger() -> None:
    gap = 6
    for shift in (1, 5, 20, 100):
        order = 2 * shift + gap - 1
        w_at_2 = gap * 2**order
        w_at_3 = gap * 3**order
        anchor_at_2 = 2 ** (2 * shift + gap)
        anchor_at_3 = 3 ** (2 * shift + gap)
        phase_at_2 = Fraction(w_at_2, anchor_at_2)
        phase_at_3 = Fraction(w_at_3, anchor_at_3)

        assert phase_at_2 == Fraction(gap, 2) == 3
        assert phase_at_3 == Fraction(gap, 3) == 2
        assert phase_at_2 * phase_at_3 == 6

        product_value = w_at_2 * w_at_3
        assert product_value == 6 ** (order + 2)
        assert valuation(Fraction(product_value), 2) == order + 2
        assert valuation(Fraction(product_value), 3) == order + 2
        assert abs(log(product_value) - (order + 2) * log(6)) < 1e-12

        # After anchor normalization, the growing valuations disappear.
        assert valuation(phase_at_2, 3) == 1
        assert valuation(phase_at_3, 2) == 1
        assert valuation(phase_at_2, 2) == 0
        assert valuation(phase_at_3, 3) == 0


def check_growing_counterexample() -> None:
    previous_ratio = None
    for rank in (4, 8, 16, 32):
        shift = rank**3
        offsets = list(range(rank))
        staircase = rank * (rank - 1) // 2
        coefficient = vandermonde(offsets)
        order = rank * shift + sum(offsets) - staircase
        assert order == rank**4
        assert coefficient == prod(factorial(j) for j in range(1, rank))

        phase_2 = Fraction(coefficient, 2**staircase)
        phase_3 = Fraction(coefficient, 3**staircase)
        phase_budget = rational_height(phase_2) + rational_height(phase_3)
        ratio = phase_budget / order
        assert ratio < 1
        if previous_ratio is not None:
            assert ratio < previous_ratio
        previous_ratio = ratio


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "MULTIPOINT_ANCHORED_PHASE_DETECTS_COMMON_SHIFT:     FALSE",
        "UNNORMALIZED_PADIC_GAIN:                            PAID_BY_ANCHOR_HEIGHT",
        "NORMALIZED_PADIC_GAIN_LINEAR_IN_CONTACT:            FALSE",
        "PRODUCT_FORMULA_ONLY_ZERO_ESTIMATE:                 NO_GO",
        "PROPER_SUBGROUP_EXCLUSION:                          NECESSARY",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_wronskian_formula()
    check_two_prime_ledger()
    check_growing_counterexample()
    check_report()
    print("MULTIPOINT_PRODUCT_FORMULA_WRONSKIAN_CHECK: PASS")
    print("POINTS: 0, 1, 2, 3")
    print("NORMALIZED_PHASES_FOR_GAP_6: Phi_2=3, Phi_3=2")
    print("COMMON_SHIFT_DETECTION_AFTER_NORMALIZATION: NONE")


if __name__ == "__main__":
    main()
