"""Checks for Pascal-window unimodularity and Newton strictness audit."""

from __future__ import annotations

from math import ceil, comb, factorial
from pathlib import Path

import sympy as sp
from flint import fmpz_mat

from check_t4_smallprime_hasse_residual_reduction import (
    local_determinantal_exponent,
    valuation,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PASCAL-WINDOW-NEWTON-STRICTNESS-AUDIT.md"


def falling_factorial_coefficients(rank: int) -> sp.Matrix:
    x = sp.symbols("x")
    matrix = sp.zeros(rank)
    for degree in range(rank):
        polynomial = sp.prod(x - index for index in range(degree))
        expanded = sp.Poly(polynomial, x)
        for row in range(degree + 1):
            matrix[row, degree] = expanded.coeff_monomial(x**row)
    return matrix


def pascal_window(size: int, start: int) -> fmpz_mat:
    return fmpz_mat(
        [[comb(start + column, row) for column in range(size)] for row in range(size)]
    )


def check_falling_factorial_unitriangularity() -> None:
    for rank in range(1, 14):
        matrix = falling_factorial_coefficients(rank)
        assert matrix.det() == 1
        for column in range(rank):
            assert matrix[column, column] == 1
            assert all(matrix[row, column] == 0 for row in range(column + 1, rank))


def check_complete_and_truncated_pascal_windows() -> None:
    tested = 0
    for size in range(1, 14):
        for start in range(12):
            full = pascal_window(size, start)
            assert int(full.det()) == 1
            smith = full.snf()
            assert [abs(int(smith[i, i])) for i in range(size)] == [1] * size
            for truncated in range(1, size + 1):
                leading = fmpz_mat(
                    [
                        [comb(start + column, row) for column in range(truncated)]
                        for row in range(truncated)
                    ]
                )
                assert int(leading.det()) == 1
                tested += 1
    assert tested > 1000


def check_newton_factorial_diagonal() -> None:
    for prime in (2, 3, 5, 7):
        for lower in range(10):
            for upper in range(lower, 15):
                direct = valuation(factorial(upper) // factorial(lower), prime)
                stepwise = sum(
                    valuation(index, prime) for index in range(lower + 1, upper + 1)
                )
                assert direct == stepwise


def check_exact_independent_window_counterexample() -> None:
    q, B, T, prime = 4, 9, 18, 3
    assert q == 2 * ceil(T / B)
    values = (
        local_determinantal_exponent(q - 1, B - 1, T, prime, False),
        local_determinantal_exponent(q - 1, B, T, prime, False),
        local_determinantal_exponent(q - 1, B - 1, T + 1, prime, False),
        local_determinantal_exponent(q - 1, B, T + 1, prime, False),
    )
    assert values == (9, 9, 14, 13)
    alpha_old = values[2] - values[0]
    alpha_new = values[3] - values[1]
    gain = alpha_old - alpha_new
    lower = T // (B + 1)
    upper = T // B
    baseline = valuation(factorial(upper) // factorial(lower), prime)
    assert (alpha_old, alpha_new, gain, lower, upper, baseline) == (5, 4, 1, 1, 2, 0)

    # Every raw consecutive partial Pascal window is saturated, so its largest
    # Smith exponent is zero and cannot account for the observed residual one.
    for size in range(1, q + 1):
        smith = pascal_window(size, q).snf()
        assert max(valuation(abs(int(smith[i, i])), prime) for i in range(size)) == 0
    assert gain - baseline == 1
    assert gain - baseline <= ceil(sp.log(T, prime))


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "det P_(q,s)=1",
        "(q,B,T,p)=(4,9,18,3)",
        "lc(I_B^q(n))=p^(-alpha_B(n-1))",
        "Half-rank Newton-strictness with one Bockstein lemma",
        "independent window charging is false",
        "does not infer the open strictness",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_falling_factorial_unitriangularity()
    check_complete_and_truncated_pascal_windows()
    check_newton_factorial_diagonal()
    check_exact_independent_window_counterexample()
    check_report_contract()
    print("T4_PASCAL_WINDOW_NEWTON_STRICTNESS=PASS")
    print("COMPLETE_Q_PASCAL_WINDOW_UNIMODULAR=PROVED")
    print("TRUNCATED_PASCAL_WINDOW_SATURATED=PROVED")
    print("NEWTON_FACTORIAL_GRADED_COST=PROVED")
    print("INDEPENDENT_WINDOW_KERNEL_SPLITTING=FALSE")
    print("NEWTON_STRICTNESS_ONE_BOCKSTEIN_LEMMA=OPEN")
    print("HALFRANK_PASCAL_TAIL_KERNEL_INDEX=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
