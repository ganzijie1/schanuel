"""Compute higher p-adic Smith profiles for the Q=5 vertical sheet pair.

At the Legendre cusp lambda -> 0, the roots 0 and lambda collide.  In the
short-Weierstrass ordering used by the division-rank checker these are
packets 0 and 2.  This script computes the Smith exponents of their 24 by 24
coefficient matrix over Z_p by valuation-pivoted elimination modulo p^8.
It also checks every row residue class separately and audits good reduction.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "check-primitive-eisenstein-division-rank.py"
PRIMES = (31, 37, 41, 43, 47)
FIRST_WEIGHTS = (6, 48)
SIZE = 24
PRECISION = 8


def load_base():
    spec = spec_from_file_location("primitive_division_rank", SOURCE)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rational_mod(value, modulus):
    numerator, denominator = map(int, sp.fraction(value))
    assert sp.gcd(denominator, modulus) == 1
    return numerator % modulus * pow(denominator % modulus, -1, modulus) % modulus


def polynomial_mod(polynomial, prime):
    return sp.Poly.from_dict(
        {
            monomial: rational_mod(coefficient, prime)
            for monomial, coefficient in polynomial.terms()
        },
        polynomial.gens[0],
        modulus=prime,
    )


def truncated_valuation(value, prime, precision):
    if value == 0:
        return precision
    valuation = 0
    while value % prime == 0:
        value //= prime
        valuation += 1
    return valuation


def smith_valuations(matrix_rows, prime, precision=PRECISION):
    """DVR Smith exponents, using precision strictly above every pivot."""
    modulus = prime**precision
    rows = [
        [rational_mod(value, modulus) for value in row]
        for row in matrix_rows
    ]
    row_count = len(rows)
    column_count = len(rows[0])
    assert row_count <= column_count
    result = []

    for diagonal in range(row_count):
        valuation, pivot_row, pivot_column = min(
            (
                truncated_valuation(rows[row][column], prime, precision),
                row,
                column,
            )
            for row in range(diagonal, row_count)
            for column in range(diagonal, column_count)
        )
        assert valuation < precision
        rows[diagonal], rows[pivot_row] = rows[pivot_row], rows[diagonal]
        for row in rows:
            row[diagonal], row[pivot_column] = row[pivot_column], row[diagonal]

        prime_power = prime**valuation
        unit = rows[diagonal][diagonal] // prime_power
        unit_inverse = pow(unit % (prime ** (precision - valuation)), -1,
                           prime ** (precision - valuation))
        rows[diagonal] = [
            value * unit_inverse % modulus for value in rows[diagonal]
        ]
        assert rows[diagonal][diagonal] == prime_power

        for row in range(diagonal + 1, row_count):
            assert rows[row][diagonal] % prime_power == 0
            multiplier = (
                rows[row][diagonal] // prime_power
            ) % (prime ** (precision - valuation))
            rows[row] = [
                (left - multiplier * right) % modulus
                for left, right in zip(rows[row], rows[diagonal])
            ]
            assert rows[row][diagonal] == 0

        for column in range(diagonal + 1, column_count):
            assert rows[diagonal][column] % prime_power == 0
            multiplier = (
                rows[diagonal][column] // prime_power
            ) % (prime ** (precision - valuation))
            for row in range(row_count):
                rows[row][column] = (
                    rows[row][column] - multiplier * rows[row][diagonal]
                ) % modulus
            assert rows[diagonal][column] == 0

        result.append(valuation)

    return result


def frobenius_trace(base, prime):
    curve_a = rational_mod(base.A, prime)
    curve_b = rational_mod(base.B, prime)
    character_sum = 0
    for coordinate in range(prime):
        value = (coordinate**3 + curve_a * coordinate + curve_b) % prime
        if value:
            character_sum += (
                1 if pow(value, (prime - 1) // 2, prime) == 1 else -1
            )
    return -character_sum


def expected_profile(period):
    lengths = [len(range(residue, SIZE, period)) for residue in range(period)]
    profile = sorted(
        exponent for length in lengths for exponent in range(length)
    )
    expected_volume = sum(length * (length - 1) // 2 for length in lengths)
    return lengths, profile, expected_volume


def factorial_row_volume(first_weight, prime):
    total = 0
    for row in range(SIZE):
        argument = first_weight + 6 * row - 1
        quotient = argument
        while quotient:
            quotient //= prime
            total += quotient
    return total


def main():
    base = load_base()
    packets = [
        base.packet_polynomial(5, torsion_x)
        for torsion_x in base.TWO_TORSION_X
    ]
    # x_L=X+1/6: packet 0 is x_L=0 and packet 2 is x_L=lambda=-1/2.
    vertical_modulus = packets[0] * packets[2]
    values = base.eisenstein_polynomials(
        (max(FIRST_WEIGHTS) + 6 * (SIZE - 1)) // 2 - 1
    )

    traces = {31: -4, 37: 2, 41: 2, 43: 4, 47: -8}
    expected_exception = {(48, 41): [0] * 20 + [1] * 3 + [2]}

    for prime in PRIMES:
        assert frobenius_trace(base, prime) == traces[prime] != 0
        reduced_modulus = polynomial_mod(vertical_modulus, prime)
        assert sp.gcd(reduced_modulus, reduced_modulus.diff()).degree() == 0

        period = (prime - 1) // sp.gcd(6, prime - 1)
        lengths, kummer_profile, expected_volume = expected_profile(period)

        for first_weight in FIRST_WEIGHTS:
            matrix = base.coefficient_matrix(
                vertical_modulus, first_weight, SIZE, values
            )
            rows = matrix.tolist()
            profile = smith_valuations(rows, prime)
            # A second precision certifies that no pivot was a truncation artefact.
            assert profile == smith_valuations(rows, prime, PRECISION + 2)

            class_profiles = []
            for residue, length in enumerate(lengths):
                residue_rows = rows[residue:SIZE:period]
                class_profile = smith_valuations(residue_rows, prime)
                assert class_profile == list(range(length))
                class_profiles.append(class_profile)

            target = expected_exception.get((first_weight, prime), kummer_profile)
            assert profile == target
            residual = sum(profile) - expected_volume
            print(
                f"p={prime}, a_p={traces[prime]}, t_p={period}, K={first_weight}: "
                f"L={lengths}, profile={profile}, E_p={expected_volume}, "
                f"delta={residual}, factorial_volume="
                f"{factorial_row_volume(first_weight, prime)}"
            )

    print(
        "Q=5 vertical sheets 02: all residue-class profiles are consecutive; "
        "the only tested residual is delta_41=1 at K=48."
    )


if __name__ == "__main__":
    main()
