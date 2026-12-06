"""Certify the Q=5 exceptional-prime Kummer--Bockstein calculation.

This checker reuses the exact division-polynomial and Eisenstein recurrence
from ``check-primitive-eisenstein-division-rank.py``.  For p=103 and 109 it
verifies, for both starting weights and all three pairs of parity sheets:

* the raw ranks are t_p=17 and 18;
* row i+t_p is a_p times row i modulo p;
* replacing each repeated row by (row[i+t_p]-a_p*row[i])/p gives full rank.

Consequently the local determinant valuations are exactly 7 and 6 and all
positive Smith exponents are one.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "check-primitive-eisenstein-division-rank.py"


def load_division_rank_module():
    spec = spec_from_file_location("primitive_eisenstein_division_rank", SOURCE)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rational_mod(value, prime, divided_by_prime=False):
    numerator, denominator = map(int, sp.fraction(value))
    assert denominator % prime != 0
    if divided_by_prime:
        assert numerator % prime == 0
        numerator //= prime
    return numerator % prime * pow(denominator % prime, -1, prime) % prime


def matrix_mod(matrix, prime):
    return [
        [rational_mod(value, prime) for value in row]
        for row in matrix.tolist()
    ]


def rank_mod(rows, prime):
    rows = [row[:] for row in rows]
    pivot_row = 0
    for column in range(len(rows[0])):
        pivot = next(
            (row for row in range(pivot_row, len(rows)) if rows[row][column]),
            None,
        )
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        inverse = pow(rows[pivot_row][column], -1, prime)
        for row in range(pivot_row + 1, len(rows)):
            if rows[row][column]:
                multiplier = rows[row][column] * inverse % prime
                rows[row] = [
                    (left - multiplier * right) % prime
                    for left, right in zip(rows[row], rows[pivot_row])
                ]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def frobenius_trace(module, prime):
    curve_a = rational_mod(module.A, prime)
    curve_b = rational_mod(module.B, prime)
    character_sum = 0
    for coordinate in range(prime):
        value = (coordinate**3 + curve_a * coordinate + curve_b) % prime
        if value:
            character_sum += 1 if pow(value, (prime - 1) // 2, prime) == 1 else -1
    return -character_sum


def saturated_rows(matrix, prime, period, trace):
    rows = matrix.tolist()
    result = [
        [rational_mod(value, prime) for value in rows[index]]
        for index in range(period)
    ]
    for index in range(period, len(rows)):
        difference = [
            rows[index][column] - trace * rows[index - period][column]
            for column in range(len(rows[index]))
        ]
        result.append(
            [rational_mod(value, prime, divided_by_prime=True) for value in difference]
        )
    return result


def main():
    module = load_division_rank_module()
    packets = [
        module.packet_polynomial(5, torsion_x)
        for torsion_x in module.TWO_TORSION_X
    ]
    size = 24
    first_weights = (6, 48)
    max_weight = max(first_weights) + 6 * (size - 1)
    values = module.eisenstein_polynomials(max_weight // 2 - 1)

    cases = (
        (103, 12, 17, 7),
        (109, -14, 18, 6),
    )
    pairs = ((0, 1), (0, 2), (1, 2))

    for prime, trace, period, expected_valuation in cases:
        assert frobenius_trace(module, prime) == trace
        assert period == (prime - 1) // sp.gcd(6, prime - 1)
        assert expected_valuation == size - period

        for first_weight in first_weights:
            for left, right in pairs:
                modulus = packets[left] * packets[right]
                matrix = module.coefficient_matrix(
                    modulus, first_weight, size, values
                )
                raw_rows = matrix_mod(matrix, prime)
                assert rank_mod(raw_rows, prime) == period

                for index in range(size - period):
                    assert all(
                        (
                            raw_rows[index + period][column]
                            - trace * raw_rows[index][column]
                        )
                        % prime
                        == 0
                        for column in range(size)
                    )

                bockstein_rows = saturated_rows(matrix, prime, period, trace)
                assert rank_mod(bockstein_rows, prime) == size
                print(
                    f"p={prime}, K={first_weight}, sheets={left}{right}: "
                    f"raw_rank={period}, bockstein_rank={size}, "
                    f"v_p(det)={expected_valuation}"
                )

    print(
        "Q=5 exceptional-prime Bockstein certificates passed: "
        "Smith profiles are (0^17,1^7) at 103 and (0^18,1^6) at 109."
    )


if __name__ == "__main__":
    main()
