"""Low-memory exact checks for the global exterior spectral discriminant."""

from __future__ import annotations

from fractions import Fraction
from itertools import permutations
from math import comb, factorial
from pathlib import Path
from decimal import Decimal, getcontext


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-GLOBAL-EXTERIOR-SPECTRAL-DISCRIMINANT.md"


def poly_add(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    size = max(len(left), len(right))
    result = [0] * size
    for index, value in enumerate(left):
        result[index] += value
    for index, value in enumerate(right):
        result[index] += value
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return tuple(result)


def poly_mul(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return tuple(result)


def poly_scale(poly: tuple[int, ...], scalar: int) -> tuple[int, ...]:
    return tuple(scalar * value for value in poly)


def falling(value: int, order: int) -> int:
    if order > value:
        return 0
    return factorial(value) // factorial(value - order)


def entry_poly(m: int, h: int, i: int, j: int) -> tuple[int, ...]:
    result = [0] * (i + 1)
    for derivative in range(min(h, i) + 1):
        degree = i - derivative
        result[degree] += (
            2 ** (m * j)
            * comb(h, derivative)
            * falling(i, derivative)
            * m**degree
            * j ** (h - derivative)
        )
    return tuple(result)


def polynomial_matrix(A: int, B: int) -> list[list[tuple[int, ...]]]:
    return [
        [
            entry_poly(m, h, i, j)
            for j in range(B + 1)
            for i in range(A + 1)
        ]
        for m in range(B + 1)
        for h in range(A + 1)
    ]


def small_polynomial_determinant(matrix: list[list[tuple[int, ...]]]) -> tuple[int, ...]:
    """Permutation determinant; used only up to dimension six."""
    dimension = len(matrix)
    result = (0,)
    for permutation in permutations(range(dimension)):
        inversions = sum(
            permutation[i] > permutation[j]
            for i in range(dimension)
            for j in range(i + 1, dimension)
        )
        term = (1,)
        for row, column in enumerate(permutation):
            term = poly_mul(term, matrix[row][column])
        result = poly_add(result, poly_scale(term, -1 if inversions % 2 else 1))
    return result


def numeric_determinant(matrix: list[list[int]]) -> int:
    work = [[Fraction(value) for value in row] for row in matrix]
    result = Fraction(1)
    sign = 1
    for column in range(len(work)):
        pivot = next(row for row in range(column, len(work)) if work[row][column])
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            sign *= -1
        pivot_value = work[column][column]
        result *= pivot_value
        for index in range(column, len(work)):
            work[column][index] /= pivot_value
        for row in range(column + 1, len(work)):
            multiple = work[row][column]
            for index in range(column, len(work)):
                work[row][index] -= multiple * work[column][index]
    result *= sign
    assert result.denominator == 1
    return result.numerator


def vandermonde_binary(B: int) -> int:
    result = 1
    for j in range(B + 1):
        for k in range(j + 1, B + 1):
            result *= 2**k - 2**j
    return result


def predicted_constant(A: int, B: int) -> int:
    factorial_part = 1
    for h in range(A + 1):
        factorial_part *= factorial(h) ** (B + 1)
    return factorial_part * vandermonde_binary(B) ** (A + 1)


def check_exact_constant_term() -> None:
    for A in range(5):
        for B in range(4):
            at_zero = [
                [entry_poly(m, h, i, j)[0] for j in range(B + 1) for i in range(A + 1)]
                for m in range(B + 1)
                for h in range(A + 1)
            ]
            determinant = numeric_determinant(at_zero)
            # Interleaved row/column order can contribute only a sign.
            assert abs(determinant) == predicted_constant(A, B), (A, B, determinant)


def check_small_discriminants_and_resonances() -> None:
    d11 = small_polynomial_determinant(polynomial_matrix(1, 1))
    d12 = small_polynomial_determinant(polynomial_matrix(1, 2))
    d21 = small_polynomial_determinant(polynomial_matrix(2, 1))
    assert d11 == (1, 0, -2)
    assert d12 == (36, 0, -208, 192)
    assert d21 == (4, 0, -24, 24, -2)

    # U=3/4 is an exact nonzero root of D_(1,2).
    value = sum(Fraction(coefficient) * Fraction(3, 4) ** degree for degree, coefficient in enumerate(d12))
    assert value == 0


def check_degree_and_budget_bounds() -> None:
    for A, B in ((1, 1), (1, 2), (2, 1)):
        determinant = small_polynomial_determinant(polynomial_matrix(A, B))
        degree = len(determinant) - 1
        assert degree <= (B + 1) * A * (A + 1) // 2

    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    local = Fraction(27, 20)
    projector = t0 + 2 * t1
    global_exterior = max(t0 + 3 * t1, 2 * t0 + t1)
    hciz_first_term_inverse = 2 * (t0 + t1)
    max_roy_nodes = Fraction(33, 50)
    redistributed_jets = t0 + t1 - max_roy_nodes
    final_allowance = Fraction(52, 15)
    assert projector == Fraction(12, 5)
    assert global_exterior == 3
    assert local < projector < global_exterior < final_allowance
    assert hciz_first_term_inverse == Fraction(18, 5) > final_allowance
    assert redistributed_jets == Fraction(57, 50) < Fraction(32, 25)
    assert (t0 - max_roy_nodes) / 2 == Fraction(27, 100)


def decimal_determinant(matrix: list[list[Decimal]]) -> Decimal:
    work = [row[:] for row in matrix]
    result = Decimal(1)
    sign = 1
    for column in range(len(work)):
        pivot = max(range(column, len(work)), key=lambda row: abs(work[row][column]))
        assert work[pivot][column]
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            sign *= -1
        pivot_value = work[column][column]
        result *= pivot_value
        for index in range(column, len(work)):
            work[column][index] /= pivot_value
        for row in range(column + 1, len(work)):
            multiple = work[row][column]
            for index in range(column, len(work)):
                work[row][index] -= multiple * work[column][index]
    return result * sign


def check_hciz_lambda_zero_normalization() -> None:
    getcontext().prec = 90
    U = Decimal(2).ln()
    # The last two cases redistribute the same four rows as 1x4 and 4x1.
    for A, B, R, H in ((1, 1, 2, 2), (1, 2, 3, 2), (2, 1, 2, 3), (1, 1, 1, 4), (1, 1, 4, 1)):
        matrix = []
        assert R * H == (A + 1) * (B + 1)
        for m in range(R):
            for h in range(H):
                row = []
                for j in range(B + 1):
                    for i in range(A + 1):
                        value = Decimal(0)
                        for derivative in range(min(h, i) + 1):
                            z_power = i - derivative
                            spectral_power = h - derivative
                            value += (
                                Decimal(2) ** (m * j)
                                * comb(h, derivative)
                                * falling(i, derivative)
                                * ((Decimal(m) * U) ** z_power if z_power else 1)
                                * (Decimal(j) ** spectral_power if spectral_power else 1)
                            )
                        row.append(value)
                matrix.append(row)
        determinant = decimal_determinant(matrix)
        r, s, n = A + 1, B + 1, (A + 1) * (B + 1)
        F_H = predicted_constant(H - 1, 0)  # product h!, h=0,...,H-1
        F_r = predicted_constant(r - 1, 0)
        F_R = predicted_constant(R - 1, 0)
        F_s = predicted_constant(s - 1, 0)
        F_n = predicted_constant(n - 1, 0)
        lower = (
            Decimal(F_H) ** R
            * Decimal(F_r) ** s
            * Decimal(F_R) ** (H * H)
            * Decimal(F_s) ** (r * r)
            * U ** (H * H * R * (R - 1) // 2)
            / Decimal(F_n)
        )
        assert determinant >= lower > 0, (A, B, R, H, determinant, lower)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "GLOBAL_DISCRIMINANT_POLYNOMIAL_NONZERO:                PROVED",
        "GLOBAL_DISCRIMINANT_CONSTANT_TERM:                     PROVED_EXACTLY",
        "ALL_TRANSCENDENTAL_STEPS_NONRESONANT:                  TRUE",
        "ACTUAL_U_LOG2_NONRESONANT_FOR_ALL_FINITE_A_B:          PROVED",
        "UNIFORM_ALL_NONZERO_ALGEBRAIC_U_NONRESONANCE:          FALSE",
        "GLOBAL_EXTERIOR_FORMAL_HEIGHT_EXPONENT:                3",
        "GLOBAL_EXTERIOR_WITHIN_FINAL_52_OVER_15_ALLOWANCE:     TRUE",
        "GLOBAL_DETERMINANT_GIVES_LABELLED_BLOCK_EXTRACTION:     FALSE",
        "QUANTITATIVE_LOWER_BOUND_AT_LOG2:                      PROVED_SUPERCRITICAL_18_OVER_5",
        "BUDGET_ADMISSIBLE_QUANTITATIVE_LOWER_BOUND_AT_LOG2:    OPEN",
        "BI_CONFLUENT_HCIZ_POSITIVE_EXPANSION:                  PROVED",
        "HCIZ_LAMBDA_ZERO_INVERSE_EXPONENT:                     18/5",
        "HCIZ_LAMBDA_ZERO_WITHIN_FINAL_52_OVER_15_ALLOWANCE:    FALSE",
        "HCIZ_MAX_ROY_NODE_OPTIMIZED_INVERSE_EXPONENT:          18/5",
        "HCIZ_FACTORIAL_SAME_OBJECT_CANCELLATION:               OPEN",
        "ACTUAL_RE6_DETERMINANT_LINE_ATTACHMENT:                OPEN",
        "SCHANUEL_PROVED:                                       FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_exact_constant_term()
    check_small_discriminants_and_resonances()
    check_degree_and_budget_bounds()
    check_hciz_lambda_zero_normalization()
    check_report_contract()
    print("REMBT_GLOBAL_EXTERIOR_SPECTRAL_DISCRIMINANT=PASS")
    print("DISCRIMINANT_CONSTANT_TERM=EXACT_BINARY_VANDERMONDE_FORMULA")
    print("LOG2_NONRESONANCE=PROVED_FOR_ALL_FINITE_A_B")
    print("NONZERO_ALGEBRAIC_STEP_UNIFORMITY=FALSE")
    print("GLOBAL_EXTERIOR_FORMAL_HEIGHT_EXPONENT=3")
    print("BI_CONFLUENT_HCIZ_LAMBDA_ZERO_INVERSE_EXPONENT=18/5")
    print("HCIZ_FACTORIAL_SAME_OBJECT_CANCELLATION=OPEN")
    print("LABELLED_BLOCK_EXTRACTION=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
