#!/usr/bin/env python3
"""Audit the raw Q=7,p=59 weight scan against Katz-disc analyticity.

The fixed first-page multiplier is legal, but the raw derivative-polynomial
packet basis fails a necessary continuity test for a Z_59-analytic Katz
moment matrix.  Consequently finite-field interpolation derivatives from
Round 29 are not certified analytic derivatives.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from flint import fmpz_mod_ctx, fmpz_mod_mat


HERE = Path(__file__).resolve().parent
P = 59
SIZE = 48
PERIOD = 29
PRECISION = 5
MODULUS = P**PRECISION


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


base = load("division_rank", "check-primitive-eisenstein-division-rank.py")
profiles = load("profiles", "check-q5-residual-distribution.py")


def determinant_mod(matrix, modulus):
    return int(fmpz_mod_mat(
        [[value % modulus for value in row] for row in matrix],
        fmpz_mod_ctx(modulus),
    ).det())


def valuation(value, cap=4):
    result = 0
    while result < cap and value % P == 0:
        value //= P
        result += 1
    return result


def main():
    packets = [
        base.packet_polynomial(7, torsion) for torsion in base.TWO_TORSION_X
    ]
    packet = profiles.polynomial_coefficients(
        packets[1] * packets[2], MODULUS
    )
    cases = {
        "base4": 4,
        "base4+p": 4 + 58 * P,
        "base32": 32,
        "base32+p": 32 + 58 * P,
        "root4": 4 + 58 * 55,
        "root4+p": 4 + 58 * (55 + P),
        "root32": 32 + 58 * 52,
        "root32+p": 32 + 58 * (52 + P),
    }
    maximum_index = (max(cases.values()) + 6 * (SIZE - 1)) // 2 - 1
    recurrence, _ = profiles.derivative_rows(
        P, PRECISION, maximum_index
    )

    raw_cache = {}
    bockstein_cache = {}

    def raw(weight):
        if weight not in raw_cache:
            raw_cache[weight] = [
                profiles.monic_remainder(
                    recurrence[weight // 2 - 1 + 3 * row],
                    packet,
                    MODULUS,
                )
                for row in range(SIZE)
            ]
        return raw_cache[weight]

    def bockstein(weight, multiplier=-64):
        key = (weight, multiplier)
        if key not in bockstein_cache:
            source = raw(weight)
            result = source[:PERIOD]
            for residue in range(SIZE - PERIOD):
                row = []
                for column in range(SIZE):
                    value = (
                        source[PERIOD + residue][column]
                        - multiplier * source[residue][column]
                    ) % MODULUS
                    assert value % P == 0
                    row.append(value // P)
                result.append(row)
            bockstein_cache[key] = result
        return bockstein_cache[key]

    # Any two fixed integral lifts of H^3 differ by p*u and give the same
    # row lattice through a determinant-one lower block transformation.
    source = raw(cases["base4"])
    first = bockstein(cases["base4"], -64)
    lift_shift = 7
    second = bockstein(cases["base4"], -64 + P * lift_shift)
    target_modulus = P ** (PRECISION - 1)
    for residue in range(SIZE - PERIOD):
        for column in range(SIZE):
            assert (
                second[PERIOD + residue][column]
                - first[PERIOD + residue][column]
                + lift_shift * source[residue][column]
            ) % target_modulus == 0

    # Necessary continuity fails in the raw packet basis: an integral
    # analytic matrix in the weight variable s must have B(s+p)=B(s) mod p.
    continuity = {}
    residual_values = {}
    for branch in ("4", "32"):
        left = bockstein(cases[f"base{branch}"])
        right = bockstein(cases[f"base{branch}+p"])
        differences = sum(
            (left[row][column] - right[row][column]) % P != 0
            for row in range(SIZE) for column in range(SIZE)
        )
        continuity[branch] = differences
        residual_values[branch] = tuple(
            determinant_mod(matrix, P**3) // P % P
            for matrix in (left, right)
        )
    assert continuity == {"4": 1223, "32": 1226}
    assert residual_values == {"4": (54, 23), "32": (30, 39)}

    # Same-residue raw divided differences exist at the two observed roots,
    # but are not Katz analytic derivatives without the missing gauge.
    root_data = {}
    for branch, root in (("4", 55), ("32", 52)):
        first_matrix = bockstein(cases[f"root{branch}"])
        second_matrix = bockstein(cases[f"root{branch}+p"])
        first_det = determinant_mod(first_matrix, P**4)
        second_det = determinant_mod(second_matrix, P**4)
        assert valuation(first_det) == valuation(second_det) == 2
        difference = (second_det - first_det) % (P**4)
        assert difference % (P**2) == 0
        g_value = first_det // (P**2) % P
        raw_difference = difference // (P**2) % P
        formal_digit = -g_value * pow(raw_difference, -1, P) % P
        root_data[branch] = (root, g_value, raw_difference, formal_digit)
    assert root_data == {
        "4": (55, 7, 31, 15),
        "32": (52, 55, 34, 14),
    }

    # Values on F_p never determine an analytic derivative without a degree
    # or Mahler-coefficient bound: X^p-X vanishes at every sample but has
    # derivative -1 modulo p at every sample.
    assert all((value**P - value) % P == 0 for value in range(P))
    assert all((P * pow(value, P - 1, P) - 1) % P == P - 1
               for value in range(P))

    print("fixed multiplier lift: -64 -> -64+59u is unitriangular (verified u=7)")
    print(f"raw continuity failures B(s+59)!=B(s) mod59: {continuity}")
    print(f"raw residual values det(B)/59 mod59 at s,s+59: {residual_values}")
    print(f"same-residue raw root quotients (j,G,H_raw,digit): {root_data}")
    print("finite F_59 samples do not determine an analytic derivative: X^59-X")


if __name__ == "__main__":
    main()
