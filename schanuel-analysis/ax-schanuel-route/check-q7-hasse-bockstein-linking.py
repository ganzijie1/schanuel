#!/usr/bin/env python3
"""Q=7 fixed-fibre Hasse/Bockstein/Smith audit at p=53 and p=83.

All high-weight recurrence calculations are exact modulo p^8.  The two
chosen primes have t_p >= 24, so every Hasse residue class has length at
most two and one divided page is sufficient.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import sympy as sp
from flint import fmpz_mod_poly_ctx


HERE = Path(__file__).resolve().parent
LEVEL = 7
SIZE = LEVEL * LEVEL - 1
SHEETS = (0, 1)
WEIGHTS = (4, 6)
PRIMES = (53, 83)
PRECISION = 7


def load_module(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rational_mod(value, modulus):
    numerator, denominator = map(int, sp.fraction(value))
    assert sp.gcd(denominator, modulus) == 1
    return numerator % modulus * pow(denominator % modulus, -1, modulus) % modulus


def packet_mod(packet, context, modulus):
    return context([
        rational_mod(packet.nth(i), modulus)
        for i in range(packet.degree() + 1)
    ])


def recurrence_rows(base, packets, prime, precision):
    # One extra p-adic digit is needed before dividing a Bockstein row by p.
    modulus = prime ** (precision + 1)
    context = fmpz_mod_poly_ctx(modulus)
    x = context([0, 1])
    packet_union = (
        packet_mod(packets[SHEETS[0]], context, modulus)
        * packet_mod(packets[SHEETS[1]], context, modulus)
    )
    assert packet_union.degree() == SIZE

    g2 = rational_mod(base.G2, modulus)
    g3 = rational_mod(base.G3, modulus)
    cubic = 4 * x**3 - g2 * x - g3
    quadratic = 6 * x**2 - rational_mod(base.G2 / 2, modulus)

    wanted = {}
    for weight in WEIGHTS:
        for row in range(SIZE):
            index = weight // 2 - 1 + 3 * row
            wanted.setdefault(index, []).append((weight, row))
    rows = {weight: [None] * SIZE for weight in WEIGHTS}

    value = x
    last = max(wanted)
    for index in range(last + 1):
        if index in wanted:
            remainder = value % packet_union
            coefficients = [int(remainder[j]) for j in range(SIZE)]
            for weight, row in wanted[index]:
                rows[weight][row] = coefficients
        if index != last:
            value = cubic * value.derivative().derivative() + quadratic * value.derivative()
    return rows, modulus


def bockstein_and_comparison(raw, prime, period, multiplier, modulus):
    repeated = SIZE - period
    bockstein = raw[:period]
    for residue in range(repeated):
        difference = [
            (raw[period + residue][j] - multiplier * raw[residue][j]) % modulus
            for j in range(SIZE)
        ]
        assert all(value % prime == 0 for value in difference)
        bockstein.append([value // prime for value in difference])

    comparison = [[0] * SIZE for _ in range(SIZE)]
    for i in range(period):
        comparison[i][i] = 1
    for residue in range(repeated):
        comparison[period + residue][residue] = multiplier
        comparison[period + residue][period + residue] = prime

    # Exact C=J*B identity at the available p-adic precision.
    for i in range(SIZE):
        for j in range(SIZE):
            reconstructed = sum(
                comparison[i][k] * bockstein[k][j] for k in range(SIZE)
            ) % modulus
            assert reconstructed == raw[i][j] % modulus
    return bockstein, comparison


def main():
    base = load_module("division_rank", "check-primitive-eisenstein-division-rank.py")
    smith = load_module("higher_smith", "check-q5-higher-bockstein-smith.py")
    packets = [
        base.packet_polynomial(LEVEL, torsion_x)
        for torsion_x in base.TWO_TORSION_X
    ]

    expected = {
        53: {"trace": -10, "period": 26, "defect": 22},
        83: {"trace": 12, "period": 41, "defect": 7},
    }
    for prime in PRIMES:
        trace = smith.frobenius_trace(base, prime)
        period = (prime - 1) // sp.gcd(6, prime - 1)
        hasse_power = 6 // sp.gcd(6, prime - 1)
        multiplier = trace**hasse_power
        assert trace == expected[prime]["trace"] != 0
        assert period == expected[prime]["period"] >= SIZE // 2
        assert SIZE - period == expected[prime]["defect"]

        # The packet union is etale at the fixed fibre.
        field_context = fmpz_mod_poly_ctx(prime)
        reduced_union = (
            packet_mod(packets[0], field_context, prime)
            * packet_mod(packets[1], field_context, prime)
        )
        assert reduced_union.gcd(reduced_union.derivative()).degree() == 0

        all_rows, modulus = recurrence_rows(base, packets, prime, PRECISION)
        for weight in WEIGHTS:
            raw = all_rows[weight]
            bockstein, comparison = bockstein_and_comparison(
                raw, prime, period, multiplier, modulus
            )
            raw_profile = smith.smith_valuations(raw, prime, PRECISION)
            bockstein_profile = smith.smith_valuations(
                bockstein, prime, PRECISION
            )
            comparison_profile = smith.smith_valuations(
                comparison, prime, PRECISION
            )
            target = [0] * period + [1] * (SIZE - period)
            assert raw_profile == comparison_profile == target
            assert bockstein_profile == [0] * SIZE

            # A second precision read from the same p^8 data excludes a
            # precision-bound pivot artefact.
            assert raw_profile == smith.smith_valuations(raw, prime, PRECISION - 1)
            assert bockstein_profile == smith.smith_valuations(
                bockstein, prime, PRECISION - 1
            )

            residual = sum(raw_profile) - sum(comparison_profile)
            assert residual == 0
            assert max(raw_profile) == 1  # no nonsplit p^2 elementary divisor
            print(
                f"Q=7 sheets=01 p={prime} a_p={trace} t_p={period} "
                f"Hasse-power={hasse_power} multiplier={multiplier} K={weight}: "
                f"Smith(C)=Smith(j)=(0^{period},1^{SIZE-period}), "
                "Smith(B)=(0^48), residual=0, no p^2 block"
            )

    print(
        "All Q=7 fixed-fibre checks passed.  These calculations make no "
        "claim about collected global q-content."
    )


if __name__ == "__main__":
    main()
