"""Tiny exact checks for the CDR Chebyshev/kernel recurrence audit."""

from __future__ import annotations

from fractions import Fraction
from math import factorial
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-CDR-EXACT-CHEBYSHEV-KERNEL-RECURRENCE-AUDIT.md"


def poly_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0) for _ in range(max(len(a), len(b)))]
    for i, value in enumerate(a):
        out[i] += value
    for i, value in enumerate(b):
        out[i] += value
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0) for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def poly_scale(a: list[Fraction], scalar: Fraction) -> list[Fraction]:
    return [scalar * value for value in a]


def poly_eval(a: list[Fraction], x: Fraction) -> Fraction:
    result = Fraction(0)
    for value in reversed(a):
        result = result * x + value
    return result


def poly_derivative(a: list[Fraction]) -> list[Fraction]:
    if len(a) == 1:
        return [Fraction(0)]
    return [Fraction(i) * a[i] for i in range(1, len(a))]


def chebyshev_composed(width: int, degree: int) -> list[Fraction]:
    # T_degree((2x-(s-1))/(s-1)), by the exact T_{n+1}=2xT_n-T_{n-1} recurrence.
    phi = [Fraction(-1), Fraction(2, width - 1)]
    if degree == 0:
        return [Fraction(1)]
    previous = [Fraction(1)]
    current = phi
    for _ in range(1, degree):
        following = poly_add(poly_scale(poly_mul(phi, current), Fraction(2)),
                             poly_scale(previous, Fraction(-1)))
        previous, current = current, following
    return current


def odd_double_factorial(derivative: int) -> int:
    result = 1
    for value in range(1, 2 * derivative, 2):
        result *= value
    return result


def chebyshev_derivative_one(degree: int, derivative: int) -> Fraction:
    numerator = 1
    for offset in range(derivative):
        numerator *= degree * degree - offset * offset
    return Fraction(numerator, odd_double_factorial(derivative))


def check_exact_chebyshev_sum() -> None:
    for width in range(3, 8):
        degree = width * width // 2 - 1
        polynomial = chebyshev_composed(width, degree)
        endpoint = abs(poly_eval(polynomial, Fraction(width)))
        exact_jet_sum = Fraction(0)
        majorant_sum = Fraction(0)
        derivative_polynomial = polynomial
        for derivative in range(width):
            majorant = (Fraction(2, width - 1) ** derivative
                         * chebyshev_derivative_one(degree, derivative))
            majorant_sum += majorant
            for node in range(width):
                value = abs(poly_eval(derivative_polynomial, Fraction(node)))
                assert value <= majorant
                exact_jet_sum += value
            derivative_polynomial = poly_derivative(derivative_polynomial)

        new_test_bound = endpoint / (width * majorant_sum)
        assert endpoint / exact_jet_sum >= new_test_bound

        old_common = Fraction(2 * degree * degree, width - 1) ** (width - 1)
        old_test_bound = endpoint / (width * width * old_common)
        assert new_test_bound > old_test_bound

        terms = [
            Fraction(2, width - 1) ** derivative
            * chebyshev_derivative_one(degree, derivative)
            for derivative in range(width)
        ]
        assert all(terms[i + 1] > terms[i] for i in range(width - 1))
        assert sum(terms) <= width * terms[-1]


def falling(value: int, derivative: int) -> int:
    if derivative > value:
        return 0
    return factorial(value) // factorial(value - derivative)


def moment(width: int, a: int, b: int) -> Fraction:
    total = 0
    for node in range(width):
        for derivative in range(width):
            if derivative <= a and derivative <= b:
                total += (falling(a, derivative) * falling(b, derivative)
                          * node ** (a + b - 2 * derivative))
    return Fraction(total)


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    if not matrix:
        return Fraction(1)
    work = [row[:] for row in matrix]
    result = Fraction(1)
    size = len(work)
    for column in range(size):
        pivot = next(row for row in range(column, size) if work[row][column])
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result = -result
        pivot_value = work[column][column]
        result *= pivot_value
        for j in range(column, size):
            work[column][j] /= pivot_value
        for row in range(column + 1, size):
            factor = work[row][column]
            for j in range(column, size):
                work[row][j] -= factor * work[column][j]
    return result


def solve(matrix: list[list[Fraction]], rhs: list[Fraction]) -> list[Fraction]:
    size = len(matrix)
    work = [matrix[i][:] + [rhs[i]] for i in range(size)]
    for column in range(size):
        pivot = next(row for row in range(column, size) if work[row][column])
        work[column], work[pivot] = work[pivot], work[column]
        pivot_value = work[column][column]
        work[column] = [value / pivot_value for value in work[column]]
        for row in range(size):
            if row == column:
                continue
            factor = work[row][column]
            work[row] = [work[row][j] - factor * work[column][j]
                         for j in range(size + 1)]
    return [work[i][-1] for i in range(size)]


def gram(width: int, size: int) -> list[list[Fraction]]:
    return [[moment(width, a, b) for b in range(size)] for a in range(size)]


def bordered_polynomial_value(width: int, degree: int, x: int) -> Fraction:
    matrix = [
        [moment(width, row, column) for column in range(degree + 1)]
        for row in range(degree)
    ]
    matrix.append([Fraction(x**column) for column in range(degree + 1)])
    return determinant(matrix)


def check_kernel_recurrence() -> None:
    for width in (2, 3):
        previous_kernel = Fraction(0)
        previous_delta = Fraction(1)
        for size in range(1, min(width * width // 2 + 1, 6)):
            matrix = gram(width, size)
            delta = determinant(matrix)
            assert delta > 0 and delta.denominator == 1
            endpoint_vector = [Fraction(width**degree) for degree in range(size)]
            inverse_times_endpoint = solve(matrix, endpoint_vector)
            direct_kernel = sum(endpoint_vector[i] * inverse_times_endpoint[i]
                                for i in range(size))

            degree = size - 1
            bordered = bordered_polynomial_value(width, degree, width)
            increment = bordered * bordered / (previous_delta * delta)
            assert direct_kernel == previous_kernel + increment
            assert increment >= 0
            previous_kernel = direct_kernel
            previous_delta = delta


def check_multiplication_is_not_self_adjoint() -> None:
    # <x,x>_s - <1,x^2>_s is exactly one first-derivative contribution
    # at each node, so the ordinary Jacobi argument is unavailable.
    for width in range(2, 9):
        assert moment(width, 1, 1) - moment(width, 0, 2) == width


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "EXACT_CHEBYSHEV_JET_SUM_LOWER_BOUND:                PROVED",
        "CHEBYSHEV_SUBLEADING_LOSS_2S_LOG_S:                 PROVED",
        "FULL_JET_SOBLEV_KERNEL_NONNEGATIVE_RECURRENCE:       PROVED",
        "KERNEL_INCREMENT_INTEGER_DETERMINANT_QUOTIENT:      PROVED",
        "ORDINARY_JACOBI_THREE_TERM_RECURRENCE_APPLIES:       FALSE",
        "FULL_HESSENBERG_MULTIPLICATION_RECURRENCE:           PROVED",
        "CDR_LOG_LOWER_OMEGA_S2:                             OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_exact_chebyshev_sum()
    check_kernel_recurrence()
    check_multiplication_is_not_self_adjoint()
    print("PASS: exact CDR Chebyshev loss and nonnegative kernel recurrence")


if __name__ == "__main__":
    main()
