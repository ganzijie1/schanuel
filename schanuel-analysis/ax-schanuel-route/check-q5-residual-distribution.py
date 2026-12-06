"""Scan Q=5 vertical-pair p-adic residuals without recomputing QQ rows.

All derivative polynomials are cached coefficientwise modulo p^N, and each
weight window only selects and reduces the required rows.  The scan covers
even K=4..120 at p=41 and ordinary square-free primes 7<=p<=199 at K=6,48.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SIZE = 24


def load_base():
    spec = spec_from_file_location(
        "division_rank", HERE / "check-primitive-eisenstein-division-rank.py"
    )
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rational_mod(value, modulus):
    numerator, denominator = map(int, sp.fraction(value))
    assert sp.gcd(denominator, modulus) == 1
    return numerator % modulus * pow(denominator % modulus, -1, modulus) % modulus


def polynomial_coefficients(polynomial, modulus):
    return [
        rational_mod(polynomial.nth(index), modulus)
        for index in range(polynomial.degree() + 1)
    ]


def trim(polynomial):
    while len(polynomial) > 1 and polynomial[-1] == 0:
        polynomial.pop()
    return polynomial


def derivative(polynomial, modulus):
    return trim(
        [(index * polynomial[index]) % modulus
         for index in range(1, len(polynomial))] or [0]
    )


def multiply(left, right, modulus):
    result = [0] * (len(left) + len(right) - 1)
    for left_index, left_value in enumerate(left):
        for right_index, right_value in enumerate(right):
            result[left_index + right_index] = (
                result[left_index + right_index] + left_value * right_value
            ) % modulus
    return trim(result)


def add(left, right, modulus):
    result = [0] * max(len(left), len(right))
    for index in range(len(result)):
        result[index] = (
            (left[index] if index < len(left) else 0)
            + (right[index] if index < len(right) else 0)
        ) % modulus
    return trim(result)


def monic_remainder(polynomial, divisor, modulus):
    result = polynomial[:]
    while len(result) >= len(divisor):
        quotient = result[-1]
        shift = len(result) - len(divisor)
        for index, value in enumerate(divisor):
            result[shift + index] = (
                result[shift + index] - quotient * value
            ) % modulus
        trim(result)
    return result + [0] * (len(divisor) - 1 - len(result))


def derivative_rows(prime, precision, maximum_index):
    modulus = prime**precision
    g2 = 7 * pow(3, -1, modulus) % modulus
    g3 = 10 * pow(27, -1, modulus) % modulus
    cubic = [-g3 % modulus, -g2 % modulus, 0, 4]
    quadratic = [-g2 * pow(2, -1, modulus) % modulus, 0, 6]
    rows = [[0, 1]]
    for _ in range(maximum_index):
        first = derivative(rows[-1], modulus)
        second = derivative(first, modulus)
        rows.append(add(
            multiply(second, cubic, modulus),
            multiply(first, quadratic, modulus),
            modulus,
        ))
    return rows, modulus


def truncated_valuation(value, prime, precision):
    if value == 0:
        return precision
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def smith_profile(matrix, prime, precision):
    matrix = [row[:] for row in matrix]
    row_count = len(matrix)
    column_count = len(matrix[0])
    modulus = prime**precision
    profile = []
    for diagonal in range(row_count):
        valuation, pivot_row, pivot_column = min(
            (
                truncated_valuation(matrix[row][column], prime, precision),
                row,
                column,
            )
            for row in range(diagonal, row_count)
            for column in range(diagonal, column_count)
        )
        assert valuation < precision
        matrix[diagonal], matrix[pivot_row] = (
            matrix[pivot_row], matrix[diagonal]
        )
        for row in matrix:
            row[diagonal], row[pivot_column] = (
                row[pivot_column], row[diagonal]
            )
        prime_power = prime**valuation
        unit_modulus = prime ** (precision - valuation)
        unit = matrix[diagonal][diagonal] // prime_power % unit_modulus
        inverse = pow(unit, -1, unit_modulus)
        matrix[diagonal] = [value * inverse % modulus
                            for value in matrix[diagonal]]
        for row in range(diagonal + 1, row_count):
            multiplier = matrix[row][diagonal] // prime_power % unit_modulus
            matrix[row] = [
                (left - multiplier * right) % modulus
                for left, right in zip(matrix[row], matrix[diagonal])
            ]
        for column in range(diagonal + 1, column_count):
            multiplier = (
                matrix[diagonal][column] // prime_power % unit_modulus
            )
            for row in range(row_count):
                matrix[row][column] = (
                    matrix[row][column]
                    - multiplier * matrix[row][diagonal]
                ) % modulus
        profile.append(valuation)
    return profile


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


def polynomial_mod(base, polynomial, prime):
    return sp.Poly.from_dict(
        {
            monomial: rational_mod(coefficient, prime)
            for monomial, coefficient in polynomial.terms()
        },
        base.x,
        modulus=prime,
    )


def period_data(prime):
    period = (prime - 1) // sp.gcd(6, prime - 1)
    lengths = [len(range(residue, SIZE, period))
               for residue in range(period)]
    volume = sum(length * (length - 1) // 2 for length in lengths)
    return int(period), int(volume), max(lengths)


def cached_profiles(packet, prime, first_weights):
    period, volume, maximum_length = period_data(prime)
    precision = maximum_length + 8
    maximum_weight = max(first_weights) + 6 * (SIZE - 1)
    maximum_index = maximum_weight // 2 - 1
    rows, modulus = derivative_rows(prime, precision, maximum_index)
    packet_modulus = polynomial_coefficients(packet, modulus)
    assert packet_modulus[-1] == 1
    results = {}
    for first_weight in first_weights:
        matrix = [
            monic_remainder(
                rows[first_weight // 2 - 1 + 3 * row],
                packet_modulus,
                modulus,
            )
            for row in range(SIZE)
        ]
        profile = smith_profile(matrix, prime, precision)
        results[first_weight] = (profile, sum(profile) - volume)
    return period, volume, results


def main():
    base = load_base()
    packets = [
        base.packet_polynomial(5, torsion_x)
        for torsion_x in base.TWO_TORSION_X
    ]
    vertical_packet = packets[0] * packets[2]

    weight_range = tuple(range(4, 121, 2))
    exceptional_component = tuple(8 + 40 * index for index in range(41))
    control_component = tuple(6 + 40 * index for index in range(41))
    all_weight_tests = tuple(sorted(set(
        weight_range + exceptional_component + control_component
    )))
    period, volume, weight_results = cached_profiles(
        vertical_packet, 41, all_weight_tests
    )
    weight_anomalies = [
        (weight, weight_results[weight][1], weight_results[weight][0])
        for weight in weight_range
        if weight_results[weight][1]
    ]
    assert period == 20 and volume == 4
    assert [(weight, delta) for weight, delta, _ in weight_anomalies] == [
        (8, 1), (48, 1), (88, 1)
    ]
    assert all(profile == [0] * 20 + [1] * 3 + [2]
               for _, _, profile in weight_anomalies)

    exceptional_deltas = [
        weight_results[weight][1] for weight in exceptional_component
    ]
    control_deltas = [weight_results[weight][1] for weight in control_component]
    assert exceptional_deltas == [1] * 15 + [2] + [1] * 25
    assert control_deltas == [0] * 41
    assert weight_results[608][0] == [0] * 20 + [1] * 3 + [3]

    excluded = []
    prime_results = []
    for prime in sp.primerange(7, 200):
        trace = frobenius_trace(base, prime)
        reduced_packet = polynomial_mod(base, vertical_packet, prime)
        square_free = sp.gcd(reduced_packet, reduced_packet.diff()).degree() == 0
        if trace == 0 or not square_free:
            excluded.append((prime, trace, square_free))
            continue
        prime_period, prime_volume, results = cached_profiles(
            vertical_packet, prime, (6, 48)
        )
        prime_results.append((
            prime,
            trace,
            prime_period,
            prime_volume,
            results[6][1],
            results[48][1],
        ))

    assert excluded == [(23, 0, True), (191, 0, True)]
    nonzero = [
        (prime, delta_six, delta_forty_eight)
        for prime, _, _, _, delta_six, delta_forty_eight in prime_results
        if delta_six or delta_forty_eight
    ]
    assert nonzero == [
        (7, 3, 42),
        (11, 1, 1),
        (13, -6, 0),
        (19, -2, 0),
        (41, 0, 1),
        (59, 1, 0),
        (163, 0, 1),
    ]

    stable = [entry for entry in prime_results if entry[0] >= 29]
    stable_nonzero = [
        (prime, delta_six, delta_forty_eight)
        for prime, _, _, _, delta_six, delta_forty_eight in stable
        if delta_six or delta_forty_eight
    ]
    assert stable_nonzero == [(41, 0, 1), (59, 1, 0), (163, 0, 1)]

    # Confirm repetition on the other two stable exceptional weight
    # components, without scanning unrelated weights.
    _, _, p59_results = cached_profiles(
        vertical_packet, 59, (6, 64, 122, 180)
    )
    _, _, p163_results = cached_profiles(
        vertical_packet, 163, (48, 210, 372)
    )
    assert [p59_results[weight][1] for weight in (6, 64, 122, 180)] == [1] * 4
    assert [p163_results[weight][1] for weight in (48, 210, 372)] == [1] * 3

    print("p=41 weight anomalies:")
    for weight, delta, profile in weight_anomalies:
        print(f"  K={weight}: delta={delta}, profile={profile}")
    print(
        "p=41 component K=8+40j, j=0..40: delta=1 except "
        "j=15 (K=608), where delta=2"
    )
    print("p=41 control K=6+40j, j=0..40: delta=0 throughout")
    print("ordinary good-prime nonzero signed raw deltas:")
    for entry in nonzero:
        print(f"  p={entry[0]}: delta(K=6)={entry[1]}, delta(K=48)={entry[2]}")
    print(f"excluded supersingular primes: {[entry[0] for entry in excluded]}")
    print(
        f"stable p>=29 sample: {len(stable)} primes, {2*len(stable)} matrices, "
        f"three nonzero residuals, all +1: {stable_nonzero}"
    )
    print("period checks: p=59 K=6 mod 58 and p=163 K=48 mod 162 stay delta=1")


if __name__ == "__main__":
    main()
