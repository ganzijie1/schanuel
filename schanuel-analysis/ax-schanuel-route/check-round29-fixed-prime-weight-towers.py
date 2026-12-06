#!/usr/bin/env python3
"""Finite weight-tower scans at (Q,p)=(5,41) and (7,59)."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from flint import fmpz_mod_ctx, fmpz_mod_mat


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


base = load("division_rank", "check-primitive-eisenstein-division-rank.py")
profiles = load("profiles", "check-q5-residual-distribution.py")


def counts(profile):
    return {value: profile.count(value) for value in sorted(set(profile))}


def determinant_mod(rows, modulus):
    return int(fmpz_mod_mat(
        [[value % modulus for value in row] for row in rows],
        fmpz_mod_ctx(modulus),
    ).det())


def divided_bockstein(raw, prime, period, multiplier, modulus):
    result = raw[:period]
    for residue in range(len(raw) - period):
        row = []
        for column in range(len(raw)):
            value = (
                raw[period + residue][column]
                - multiplier * raw[residue][column]
            ) % modulus
            assert value % prime == 0
            row.append(value // prime)
        result.append(row)
    return result


def degree_lt_p_interpolant_derivative(values, root, prime):
    # This is only the derivative of the degree < p representative of a
    # function on F_p.  It is not a Katz-disc derivative without a separate
    # integral analytic interpolation theorem.
    return sum(
        values[index] * pow((root - index) % prime, -1, prime)
        for index in range(prime) if index != root
    ) % prime


def q5_scan():
    prime, size = 41, 24
    packets = [
        base.packet_polynomial(5, torsion) for torsion in base.TWO_TORSION_X
    ]
    packet = packets[0] * packets[2]
    first_period = tuple(range(4, 44, 2))
    lifted_component = tuple(8 + 40 * index for index in range(41))
    weights = tuple(sorted(set(first_period + lifted_component)))
    period, volume, result = profiles.cached_profiles(packet, prime, weights)
    assert (period, volume) == (20, 4)
    first_hits = [weight for weight in first_period if result[weight][1]]
    assert first_hits == [8]
    exceptional = []
    for index, weight in enumerate(lifted_component):
        profile, delta = result[weight]
        if index == 15:
            assert (weight, delta, counts(profile)) == (
                608, 2, {0: 20, 1: 3, 3: 1}
            )
            exceptional.append((weight, delta, counts(profile)))
        else:
            assert delta == 1 and counts(profile) == {0: 20, 1: 3, 2: 1}
    # Residual determinant F(j)=det(B_j)/p over the complete j mod p line.
    precision = 5
    modulus = prime**precision
    coefficients = profiles.polynomial_coefficients(packet, modulus)
    maximum_index = (max(lifted_component) + 6 * (size - 1)) // 2 - 1
    rows, _ = profiles.derivative_rows(prime, precision, maximum_index)
    values = []
    root_quotient = None
    for index, weight in enumerate(lifted_component):
        raw = [
            profiles.monic_remainder(
                rows[weight // 2 - 1 + 3 * row], coefficients, modulus
            )
            for row in range(size)
        ]
        bockstein = divided_bockstein(raw, prime, 20, 8, modulus)
        determinant = determinant_mod(bockstein, prime**3)
        assert determinant % prime == 0
        values.append(determinant // prime % prime)
        if index == 15:
            root_quotient = determinant // (prime**2) % prime
    interpolant_derivative = degree_lt_p_interpolant_derivative(
        values, 15, prime
    )
    assert interpolant_derivative == 0 and root_quotient == 20
    return first_hits, exceptional, (
        15, interpolant_derivative, root_quotient, None
    )


def q7_scan():
    prime, size, precision = 59, 48, 6
    modulus = prime**precision
    packets = [
        base.packet_polynomial(7, torsion) for torsion in base.TWO_TORSION_X
    ]
    packet_coefficients = profiles.polynomial_coefficients(
        packets[1] * packets[2], modulus
    )
    first_period = tuple(range(4, 62, 2))
    branches = tuple(sorted(
        start + 58 * index
        for start in (4, 32)
        for index in range(59)
    ))
    weights = tuple(sorted(set(first_period + branches)))
    maximum_index = (max(weights) + 6 * (size - 1)) // 2 - 1
    rows, _ = profiles.derivative_rows(
        prime, precision, maximum_index
    )
    results = {}
    branch_values = {4: [None] * prime, 32: [None] * prime}
    root_quotients = {}
    for weight in weights:
        matrix = [
            profiles.monic_remainder(
                rows[weight // 2 - 1 + 3 * row],
                packet_coefficients,
                modulus,
            )
            for row in range(size)
        ]
        profile = profiles.smith_profile(matrix, prime, precision)
        results[weight] = (profile, sum(profile) - 19)
        for start in (4, 32):
            difference = weight - start
            if difference >= 0 and difference % 58 == 0:
                index = difference // 58
                if index < prime:
                    bockstein = divided_bockstein(
                        matrix, prime, 29, -64, modulus
                    )
                    determinant = determinant_mod(bockstein, prime**3)
                    assert determinant % prime == 0
                    branch_values[start][index] = determinant // prime % prime
                    if determinant % (prime**2) == 0:
                        root_quotients[start, index] = (
                            determinant // (prime**2) % prime
                        )

    first_hits = [weight for weight in first_period if results[weight][1]]
    assert first_hits == [4, 32]
    exceptional = []
    for weight in branches:
        profile, delta = results[weight]
        if weight in (3048, 3194):
            assert delta == 2 and counts(profile) == {0: 29, 1: 18, 3: 1}
            exceptional.append((weight, delta, counts(profile)))
        else:
            assert delta == 1 and counts(profile) == {0: 29, 1: 18, 2: 1}
    assert all(value is not None for values in branch_values.values() for value in values)
    root_data = []
    for start, root, expected_derivative, expected_quotient, expected_formal in (
        (4, 55, 11, 7, 53),
        (32, 52, 39, 55, 47),
    ):
        interpolant_derivative = degree_lt_p_interpolant_derivative(
            branch_values[start], root, prime
        )
        quotient = root_quotients[start, root]
        formal_interpolant_digit = (
            -quotient * pow(interpolant_derivative, -1, prime) % prime
        )
        assert (interpolant_derivative, quotient, formal_interpolant_digit) == (
            expected_derivative, expected_quotient, expected_formal
        )
        root_data.append((
            start, root, interpolant_derivative, quotient,
            formal_interpolant_digit,
        ))
    return first_hits, exceptional, root_data


def main():
    q5_hits, q5_exceptional, q5_root = q5_scan()
    q7_hits, q7_exceptional, q7_roots = q7_scan()
    print(f"Q=5,p=41 first weight period hits: {q5_hits}")
    print(
        "Q=5 K=8+40j, 0<=j<=40: p^2 block throughout; "
        f"p^3 lift={q5_exceptional}"
    )
    print(
        "Q=5 finite-field function data "
        f"(j,degree<p derivative,G,formal digit)={q5_root}"
    )
    print(f"Q=7,p=59 first weight period hits: {q7_hits}")
    print(
        "Q=7 K=4+58j or 32+58j, 0<=j<=58: p^2 block throughout; "
        f"p^3 lifts={q7_exceptional}"
    )
    print(
        "Q=7 finite-field function data, not Katz derivatives "
        f"(start,j,degree<p derivative,G,formal digit)={q7_roots}"
    )
    print("No p^4 block occurs in either finite scan.")


if __name__ == "__main__":
    main()
