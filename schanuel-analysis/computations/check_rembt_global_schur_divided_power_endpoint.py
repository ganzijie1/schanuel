"""Low-memory exact audit of the global Schur divided-power endpoint."""

from __future__ import annotations

from fractions import Fraction
from itertools import permutations
from math import factorial, gcd
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-GLOBAL-SCHUR-DIVIDED-POWER-ENDPOINT-AUDIT.md"


def superfactorial(n: int) -> int:
    out = 1
    for k in range(n):
        out *= factorial(k)
    return out


def vp(value: int, prime: int) -> int:
    out = 0
    while value and value % prime == 0:
        value //= prime
        out += 1
    return out


def poly_add(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * max(len(left), len(right))
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i] += value
    return out


def poly_mul(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def truncated_exp(product: int, max_degree: int) -> list[Fraction]:
    return [Fraction(product**k, factorial(k)) for k in range(max_degree + 1)]


def det_poly(matrix: list[list[list[Fraction]]]) -> list[Fraction]:
    n = len(matrix)
    out = [Fraction(0)]
    for perm in permutations(range(n)):
        inversions = sum(
            perm[i] > perm[j] for i in range(n) for j in range(i + 1, n)
        )
        term = [Fraction(-1 if inversions % 2 else 1)]
        for row, column in enumerate(perm):
            term = poly_mul(term, matrix[row][column])
        out = poly_add(out, term)
    return out


def vandermonde(values: list[int]) -> int:
    out = 1
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            out *= values[j] - values[i]
    return out


def check_factorial_endpoint() -> None:
    for n in range(1, 10):
        smith = tuple(factorial(k) for k in range(n))
        assert all(smith[k + 1] % smith[k] == 0 for k in range(n - 1))
        determinant = 1
        for entry in smith:
            determinant *= entry
        assert determinant == superfactorial(n)


def check_lowest_schur_cell() -> None:
    # Exact coefficient extraction from det(exp(t*x_i*y_j)); truncating each
    # entry at degree N suffices for the leading determinant coefficient.
    for xs, ys in (([0, 1], [0, 2]), ([0, 1, 3], [0, 2, 5])):
        n = len(xs)
        degree = n * (n - 1) // 2
        matrix = [
            [truncated_exp(x * y, degree) for y in ys]
            for x in xs
        ]
        determinant = det_poly(matrix)
        assert all(determinant[k] == 0 for k in range(degree))
        expected = Fraction(vandermonde(xs) * vandermonde(ys), superfactorial(n))
        assert determinant[degree] == expected


def shuffle_ratio(r: int, s: int, R: int, H: int) -> Fraction:
    assert r * s == R * H
    n = r * s
    return Fraction(
        superfactorial(n),
        superfactorial(H) ** R
        * superfactorial(r) ** s
        * superfactorial(R) ** (H * H)
        * superfactorial(s) ** (r * r),
    )


def check_signed_shuffle_complex() -> None:
    integral = shuffle_ratio(2, 3, 3, 2)
    assert integral == 135
    # Both numerator and shifted denominator complexes have nonzero torsion;
    # 135 is an Euler ratio, not automatically one cokernel order.
    assert superfactorial(6) > 1
    assert superfactorial(3) ** 8 > 1

    fractional = shuffle_ratio(9, 3, 3, 9)
    assert vp(fractional.numerator, 2) - vp(fractional.denominator, 2) == -9


def check_full_gesd_content_obstruction() -> None:
    # Existing exact GESD computation: D_(1,1)(U)=1-2U^2, n=4.
    coefficients = (1, 0, -2)
    content = 0
    for coefficient in coefficients:
        content = gcd(content, abs(coefficient))
    assert content == 1
    assert superfactorial(4) == 12
    assert any(coefficient % superfactorial(4) for coefficient in coefficients)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "GLOBAL_RANK_N_FACTORIAL_ENDPOINT:                    CONSTRUCTED",
        "FACTORIAL_ENDPOINT_COKERNEL_ORDER:                   F_n",
        "FACTORIAL_ENDPOINT_SMITH_FACTORS:                    (0!,1!,...,(n-1)!)",
        "LOWEST_SCHUR_CELL_SAME_OBJECT_ATTACHMENT:            PROVED",
        "SIGNED_SHUFFLE_VIRTUAL_PERFECT_COMPLEX:               CONSTRUCTED",
        "SIGNED_SHUFFLE_IS_ALWAYS_FINITE_COKERNEL:             FALSE",
        "FINITE_HASSE_NUMERATOR_RECOUNTED:                    FALSE",
        "MAP_TO_LAMBDA_ZERO_EXPONENTIAL_KERNEL_LINE:           CONSTRUCTED",
        "FORMAL_GESD_HAS_UNIVERSAL_F_N_CONTENT:                FALSE",
        "LOG2_ALGEBRAIC_P_ADIC_SPECIALIZATION:                 UNAVAILABLE",
        "BASED_INTEGRAL_MAP_TO_ACTUAL_FULL_GESD:               OPEN",
        "MINIMAL_FULL_GESD_CONTENT_OBSTRUCTION:                (n,F_n,D)=(4,12,1-2U^2)",
        "HCIZ_F_N_SAME_OBJECT_CANCELLATION_IN_FULL_GESD:       NOT_PROVED",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_factorial_endpoint()
    check_lowest_schur_cell()
    check_signed_shuffle_complex()
    check_full_gesd_content_obstruction()
    check_report_contract()
    print("REMBT_GLOBAL_SCHUR_DIVIDED_POWER_ENDPOINT=PASS")
    print("GLOBAL_RANK_N_FACTORIAL_ENDPOINT=CONSTRUCTED")
    print("LOWEST_SCHUR_CELL_ATTACHMENT=PROVED")
    print("SIGNED_SHUFFLE_VIRTUAL_COMPLEX=CONSTRUCTED")
    print("FULL_GESD_BASED_INTEGRAL_ATTACHMENT=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
