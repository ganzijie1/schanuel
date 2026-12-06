#!/usr/bin/env python3
"""Direct DVR elimination in Z_3[rho]/(rho^2-3).

This avoids doubling an N by N ramified matrix to a 2N by 2N norm
matrix.  It is a certificate only when the returned determinant valuation
is below the requested 3-adic precision.
"""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter
from pathlib import Path
from time import perf_counter


_PATH = Path(__file__).with_name("analyze-ramified-cartier-smith.py")
_SPEC = importlib.util.spec_from_file_location("ramified_cartier", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_R = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_R)


Pair = tuple[int, int]


def rho_valuation(value: Pair, precision: int) -> int:
    a, b = value
    cap = 2 * precision

    def v3(number: int) -> int:
        if number == 0:
            return precision
        result = 0
        while number % 3 == 0:
            number //= 3
            result += 1
        return result

    return min(2 * v3(a), 2 * v3(b) + 1, cap)


def multiply(left: Pair, right: Pair, modulus: int) -> Pair:
    a, b = left
    c, d = right
    return ((a * c + 3 * b * d) % modulus, (a * d + b * c) % modulus)


def divide_by_rho_power(value: Pair, power: int) -> Pair:
    a, b = value
    quotient, odd = divmod(power, 2)
    factor = 3**quotient
    if not odd:
        return a // factor, b // factor
    return b // factor, a // (3 * factor)


def unit_inverse(value: Pair, modulus: int) -> Pair:
    a, b = value
    norm = (a * a - 3 * b * b) % modulus
    inverse_norm = pow(norm, -1, modulus)
    return a * inverse_norm % modulus, -b * inverse_norm % modulus


def quotient(numerator: Pair, denominator: Pair, precision: int, modulus: int) -> Pair:
    valuation = rho_valuation(denominator, precision)
    assert rho_valuation(numerator, precision) >= valuation
    unit = divide_by_rho_power(denominator, valuation)
    reduced = divide_by_rho_power(numerator, valuation)
    return multiply(reduced, unit_inverse(unit, modulus), modulus)


def ramified_matrix(L: int, precision: int, angular_parity: int) -> tuple[list[list[Pair]], int]:
    all_rows, _data = _R._S._N.selected_rows(L)
    all_cols = _R._S._N.columns(L)
    rows = [row for row in all_rows if row[1] % 2 == angular_parity]
    cols = [
        column
        for column in all_cols
        if (column[0] + column[2] - column[3]) % 2 == angular_parity
    ]
    assert len(rows) == len(cols)
    maximum_a = max(q for q, _n in rows)
    modulus = 3**precision
    d_table = _R.h_power_table(2 * L, maximum_a, precision)
    inverse_two = pow(2, -1, modulus)
    matrix: list[list[Pair]] = [[(0, 0) for _ in cols] for _ in rows]

    for column, (e, r, k, ell) in enumerate(cols):
        w = r + k + ell
        m = e + k - ell
        i0 = L + w + m
        j0 = L + w - m
        units = _R._S._N.unit_coefficients(e, r)
        scalar = pow(inverse_two, k + ell, modulus)
        for row, (q, n) in enumerate(rows):
            i = L + q + n
            j = L + q - n
            even = 0
            odd = 0
            for h, amplitude in enumerate(units):
                di = i - i0 - h
                dj = j - j0 - h
                if di < 0 or dj < 0 or di % 4 or dj % 4:
                    continue
                coefficient = (
                    amplitude
                    * scalar
                    * d_table[k][di // 4]
                    * d_table[ell][dj // 4]
                ) % modulus
                if h % 2:
                    odd = (odd + pow(3, (h - 1) // 2, modulus) * coefficient) % modulus
                else:
                    even = (even + pow(3, h // 2, modulus) * coefficient) % modulus
            matrix[row][column] = even, odd
    return matrix, modulus


def determinant_dvr(
    matrix: list[list[Pair]], precision: int, modulus: int
) -> tuple[Pair, list[int]]:
    size = len(matrix)
    determinant: Pair = (1, 0)
    pivot_valuations: list[int] = []
    negative = False
    for column in range(size):
        pivot_row = min(
            range(column, size),
            key=lambda row: rho_valuation(matrix[row][column], precision),
        )
        pivot = matrix[pivot_row][column]
        if rho_valuation(pivot, precision) >= 2 * precision:
            return (0, 0), pivot_valuations
        if pivot_row != column:
            matrix[column], matrix[pivot_row] = matrix[pivot_row], matrix[column]
            negative = not negative
        pivot = matrix[column][column]
        inverse_unit = unit_inverse(
            divide_by_rho_power(pivot, rho_valuation(pivot, precision)), modulus
        )
        pivot_valuation = rho_valuation(pivot, precision)
        pivot_valuations.append(pivot_valuation)
        for row in range(column + 1, size):
            entry = matrix[row][column]
            if entry == (0, 0):
                continue
            assert rho_valuation(entry, precision) >= pivot_valuation
            reduced = divide_by_rho_power(entry, pivot_valuation)
            factor = multiply(reduced, inverse_unit, modulus)
            target = matrix[row]
            source = matrix[column]
            eliminated = multiply(factor, pivot, modulus)
            assert eliminated == entry, (column, row, entry, eliminated)
            for following in range(column + 1, size):
                product = multiply(factor, source[following], modulus)
                target[following] = (
                    (target[following][0] - product[0]) % modulus,
                    (target[following][1] - product[1]) % modulus,
                )
            target[column] = (0, 0)
        determinant = multiply(determinant, pivot, modulus)
    if negative:
        determinant = (-determinant[0] % modulus, -determinant[1] % modulus)
    return determinant, pivot_valuations


def smith_dvr(
    matrix: list[list[Pair]], precision: int, modulus: int
) -> tuple[Pair, list[int]]:
    """Diagonalize over the DVR by globally minimal-valuation pivots."""
    size = len(matrix)
    determinant: Pair = (1, 0)
    exponents: list[int] = []
    negative = False
    for diagonal in range(size):
        best_row = diagonal
        best_column = diagonal
        best_valuation = 2 * precision
        for row in range(diagonal, size):
            current = matrix[row]
            for column in range(diagonal, size):
                value = rho_valuation(current[column], precision)
                if value < best_valuation:
                    best_row, best_column, best_valuation = row, column, value
                    if value == 0:
                        break
            if best_valuation == 0:
                break
        if best_valuation >= 2 * precision:
            return (0, 0), exponents
        if best_row != diagonal:
            matrix[diagonal], matrix[best_row] = matrix[best_row], matrix[diagonal]
            negative = not negative
        if best_column != diagonal:
            for row in range(size):
                matrix[row][diagonal], matrix[row][best_column] = (
                    matrix[row][best_column],
                    matrix[row][diagonal],
                )
            negative = not negative

        pivot = matrix[diagonal][diagonal]
        pivot_valuation = rho_valuation(pivot, precision)
        assert pivot_valuation == best_valuation
        exponents.append(pivot_valuation)
        unit = divide_by_rho_power(pivot, pivot_valuation)
        inverse_unit = unit_inverse(unit, modulus)

        for row in range(diagonal + 1, size):
            entry = matrix[row][diagonal]
            if entry == (0, 0):
                continue
            assert rho_valuation(entry, precision) >= pivot_valuation
            reduced = divide_by_rho_power(entry, pivot_valuation)
            factor = multiply(reduced, inverse_unit, modulus)
            assert multiply(factor, pivot, modulus) == entry
            target = matrix[row]
            source = matrix[diagonal]
            for column in range(diagonal + 1, size):
                product = multiply(factor, source[column], modulus)
                target[column] = (
                    (target[column][0] - product[0]) % modulus,
                    (target[column][1] - product[1]) % modulus,
                )
            target[diagonal] = (0, 0)

        # The pivot divides the rest of its row.  Conceptual column
        # operations clear that row and do not alter the remaining block,
        # because the pivot column is now zero below the diagonal.
        for column in range(diagonal + 1, size):
            entry = matrix[diagonal][column]
            if entry == (0, 0):
                continue
            assert rho_valuation(entry, precision) >= pivot_valuation
            reduced = divide_by_rho_power(entry, pivot_valuation)
            factor = multiply(reduced, inverse_unit, modulus)
            assert multiply(factor, pivot, modulus) == entry
            matrix[diagonal][column] = (0, 0)

        determinant = multiply(determinant, pivot, modulus)
    assert exponents == sorted(exponents)
    if negative:
        determinant = (-determinant[0] % modulus, -determinant[1] % modulus)
    return determinant, exponents


def verify(
    L: int, precision: int, angular_parity: int, smith: bool = False
) -> dict[str, object]:
    started = perf_counter()
    matrix, modulus = ramified_matrix(L, precision, angular_parity)
    built = perf_counter()
    determinant, pivot_valuations = (
        smith_dvr(matrix, precision, modulus)
        if smith
        else determinant_dvr(matrix, precision, modulus)
    )
    finished = perf_counter()
    valuation = rho_valuation(determinant, precision)
    # Each component is known modulo 3^precision, hence the pair is known
    # modulo rho^(2*precision).  This is twice the precision available after
    # first taking the quadratic norm down to Z_3.
    certified = valuation < 2 * precision
    unit = divide_by_rho_power(determinant, valuation) if valuation < 2 * precision else None
    smith_tails = None
    if smith and pivot_valuations:
        smith_tails = [
            sum(exponent >= order for exponent in pivot_valuations)
            for order in range(1, max(pivot_valuations) + 1)
        ]
    return {
        "L": L,
        "angular_parity": angular_parity,
        "size": len(matrix),
        "3_adic_precision": precision,
        "rho_valuation": valuation,
        "available_rho_precision": 2 * precision,
        "certified_nonzero": certified,
        "leading_unit_mod_3": None if unit is None else (unit[0] % 3, unit[1] % 3),
        "pivot_mode": "smith" if smith else "column",
        "pivot_valuation_histogram": dict(sorted(Counter(pivot_valuations).items())),
        "smith_tail_counts": smith_tails,
        "build_seconds": round(built - started, 3),
        "elimination_seconds": round(finished - built, 3),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2])
    parser.add_argument("--precision", type=int, default=400)
    parser.add_argument("--angular-parity", type=int, choices=[0, 1])
    parser.add_argument("--smith", action="store_true")
    args = parser.parse_args()
    parities = [args.angular_parity] if args.angular_parity is not None else [0, 1]
    for degree in args.degrees:
        for parity in parities:
            print(verify(degree, args.precision, parity, args.smith), flush=True)
