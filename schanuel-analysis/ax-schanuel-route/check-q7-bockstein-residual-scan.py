#!/usr/bin/env python3
"""Finite Q=7 Bockstein residual scan, 47 <= p <= 400.

Scans good ordinary primes with t_p >= 24, all three sheet pairs, and
K=4,6.  A hit means that the once-divided Bockstein matrix B is singular
modulo p, not merely that the raw comparison matrix C is singular.
"""

from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path
from math import gcd

import sympy as sp
from flint import fmpz_mod_poly_ctx


HERE = Path(__file__).resolve().parent
SIZE = 48
WEIGHTS = (4, 6)
PAIRS = tuple(combinations(range(3), 2))


def load_module(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rational_mod(value, modulus):
    numerator, denominator = map(int, sp.fraction(value))
    assert gcd(denominator, modulus) == 1
    return numerator % modulus * pow(denominator % modulus, -1, modulus) % modulus


def rank_mod(rows, prime):
    rows = [[value % prime for value in row] for row in rows]
    rank = 0
    for column in range(len(rows[0])):
        pivot = next(
            (row for row in range(rank, len(rows)) if rows[row][column]), None
        )
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, prime)
        for row in range(rank + 1, len(rows)):
            if rows[row][column]:
                multiplier = rows[row][column] * inverse % prime
                for j in range(column, len(rows[0])):
                    rows[row][j] = (
                        rows[row][j] - multiplier * rows[rank][j]
                    ) % prime
        rank += 1
    return rank


def recurrence_rows(base, packets, prime, precision):
    modulus = prime ** (precision + 1)
    context = fmpz_mod_poly_ctx(modulus)
    x = context([0, 1])
    packet_mod = [
        context([rational_mod(packet.nth(i), modulus) for i in range(25)])
        for packet in packets
    ]
    unions = [packet_mod[left] * packet_mod[right] for left, right in PAIRS]

    g2 = rational_mod(base.G2, modulus)
    cubic = 4 * x**3 - g2 * x - rational_mod(base.G3, modulus)
    quadratic = 6 * x**2 - rational_mod(base.G2 / 2, modulus)
    wanted = {}
    for weight in WEIGHTS:
        for row in range(SIZE):
            wanted.setdefault(weight // 2 - 1 + 3 * row, []).append((weight, row))
    rows = {(pair, weight): [None] * SIZE
            for pair in range(3) for weight in WEIGHTS}

    value = x
    last = max(wanted)
    for index in range(last + 1):
        if index in wanted:
            coefficients = [
                [int((value % union)[j]) for j in range(SIZE)]
                for union in unions
            ]
            for weight, row in wanted[index]:
                for pair in range(3):
                    rows[pair, weight][row] = coefficients[pair]
        if index != last:
            value = cubic * value.derivative().derivative() + quadratic * value.derivative()
    return rows, packet_mod, modulus


def divide_rows(raw, prime, period, multiplier, modulus):
    bockstein = raw[:period]
    for residue in range(SIZE - period):
        difference = [
            (raw[period + residue][j] - multiplier * raw[residue][j]) % modulus
            for j in range(SIZE)
        ]
        assert all(value % prime == 0 for value in difference)
        bockstein.append([value // prime for value in difference])
    return bockstein


def comparison_matrix(prime, period, multiplier):
    matrix = [[0] * SIZE for _ in range(SIZE)]
    for i in range(period):
        matrix[i][i] = 1
    for residue in range(SIZE - period):
        matrix[period + residue][residue] = multiplier
        matrix[period + residue][period + residue] = prime
    return matrix


def main():
    base = load_module("division_rank", "check-primitive-eisenstein-division-rank.py")
    smith = load_module("higher_smith", "check-q5-higher-bockstein-smith.py")
    packets = [
        base.packet_polynomial(7, torsion_x)
        for torsion_x in base.TWO_TORSION_X
    ]

    scanned_primes = []
    exceptions = []
    for prime in sp.primerange(47, 401):
        if prime == 7:
            continue
        trace = smith.frobenius_trace(base, prime)
        period = (prime - 1) // gcd(6, prime - 1)
        if trace == 0 or period < 24:
            continue
        hasse_power = 6 // gcd(6, prime - 1)
        multiplier = trace**hasse_power
        rows, packet_mod, modulus = recurrence_rows(
            base, packets, prime, precision=1
        )

        # All three packet unions must be etale at the fixed fibre.
        field = fmpz_mod_poly_ctx(prime)
        reduced = [field([int(packet_mod[i][j]) % prime for j in range(25)])
                   for i in range(3)]
        assert all(
            (reduced[left] * reduced[right]).gcd(
                (reduced[left] * reduced[right]).derivative()
            ).degree() == 0
            for left, right in PAIRS
        )

        scanned_primes.append(prime)
        for pair_index, pair in enumerate(PAIRS):
            for weight in WEIGHTS:
                bockstein = divide_rows(
                    rows[pair_index, weight], prime, period, multiplier, modulus
                )
                rank = rank_mod(bockstein, prime)
                if rank < SIZE:
                    exceptions.append((prime, pair, weight, rank))

    assert len(scanned_primes) == 52
    assert exceptions == [(59, (1, 2), 4, 47)]
    assert len(scanned_primes) * len(PAIRS) * len(WEIGHTS) == 312

    # Lift the unique hit to p^8 and determine the complete Smith extension.
    prime = 59
    trace = smith.frobenius_trace(base, prime)
    period = (prime - 1) // gcd(6, prime - 1)
    hasse_power = 6 // gcd(6, prime - 1)
    multiplier = trace**hasse_power
    assert (trace, period, hasse_power, multiplier) == (-4, 29, 3, -64)
    rows, _, modulus = recurrence_rows(base, packets, prime, precision=7)
    pair_index = PAIRS.index((1, 2))
    comparison = comparison_matrix(prime, period, multiplier)

    expected = {
        4: {
            "C": [0] * 29 + [1] * 18 + [2],
            "B": [0] * 47 + [1],
            "j": [0] * 29 + [1] * 19,
        },
        6: {
            "C": [0] * 29 + [1] * 19,
            "B": [0] * 48,
            "j": [0] * 29 + [1] * 19,
        },
    }
    for weight in WEIGHTS:
        raw = rows[pair_index, weight]
        bockstein = divide_rows(raw, prime, period, multiplier, modulus)
        profiles = {
            "C": smith.smith_valuations(raw, prime, 7),
            "B": smith.smith_valuations(bockstein, prime, 7),
            "j": smith.smith_valuations(comparison, prime, 7),
        }
        assert profiles == expected[weight]
        assert all(
            profile == smith.smith_valuations(
                {"C": raw, "B": bockstein, "j": comparison}[name], prime, 6
            )
            for name, profile in profiles.items()
        )
        print(f"p=59 sheets=12 K={weight}: {profiles}")

    print(f"scanned primes ({len(scanned_primes)}): {scanned_primes}")
    print("312 finite cases scanned; unique B mod p singularity:", exceptions)
    print("K=4 has a nonsplit p^2 block; this is fixed-fibre data only.")


if __name__ == "__main__":
    main()
