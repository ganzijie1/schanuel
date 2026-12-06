#!/usr/bin/env python3
"""Height-aware maximal-minor experiment for the rational Ferrers prefix.

The global matrix is constructed once over Q.  Each row is first multiplied
by its least common denominator (raw cleared matrix), then optionally divided
by its full integer content (canonical primitive-row saturation).  No prime-
dependent Bockstein matrices are combined.
"""

from __future__ import annotations

from argparse import ArgumentParser
from functools import reduce
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from math import gcd, lcm, log
from pathlib import Path

from flint import fmpz_mat


HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("ferrers", HERE / "analyze-periodic-hermite-ferrers-minors.py")
FERRERS = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(FERRERS)


def ceil_two_thirds(D: int) -> int:
    h = 0
    while h**3 < D**2:
        h += 1
    return h


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    old_r, r = abs(a), abs(b)
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def strip_D_smooth(n: int, D: int) -> tuple[int, dict[int, int]]:
    residue = abs(n)
    factors = {}
    for p in range(2, D + 1):
        # Testing composites is harmless, but record only the first divisor;
        # after prime divisors are stripped no composite contributes.
        exponent = 0
        while residue and residue % p == 0:
            residue //= p
            exponent += 1
        if exponent:
            factors[p] = exponent
    return residue, factors


def global_integer_normalizations(D: int):
    h = ceil_two_thirds(D) + 1
    labels, rational = FERRERS.top_matrix(D, h, None)
    raw_rows = []
    row_denominators = []
    row_contents = []
    primitive_rows = []
    for i in range(rational.nrows()):
        denominator = 1
        for j in range(rational.ncols()):
            denominator = lcm(denominator, int(rational[i, j].denominator))
        row = [
            int(rational[i, j].numerator)
            * (denominator // int(rational[i, j].denominator))
            for j in range(rational.ncols())
        ]
        content = reduce(gcd, (abs(x) for x in row))
        raw_rows.append(row)
        primitive_rows.append([x // content for x in row])
        row_denominators.append(denominator)
        row_contents.append(content)
    return h, labels, raw_rows, primitive_rows, row_denominators, row_contents


def maximal_minors(rows: list[list[int]]):
    matrix = fmpz_mat(rows)
    R, N = matrix.nrows(), matrix.ncols()
    answer = []
    for cols in combinations(range(N), R):
        minor = fmpz_mat([[matrix[i, j] for j in cols] for i in range(R)])
        determinant = int(minor.det())
        if determinant:
            answer.append((abs(determinant), cols))
    return answer


def greedy_bezout_certificate(minors: list[tuple[int, tuple[int, ...]]], target: int):
    """A deterministic sparse certificate, not a globally shortest one."""
    # Duplicate determinant values cannot improve a gcd certificate.
    unique = {}
    for value, cols in minors:
        unique.setdefault(value, cols)
    values = sorted((value, cols) for value, cols in unique.items())
    selected = [(values[0][0], values[0][1], 1)]
    current = values[0][0]
    used = {values[0][0]}
    while current != target:
        candidates = []
        for value, cols in values:
            if value in used:
                continue
            new_gcd = gcd(current, value)
            if new_gcd == current:
                continue
            g, x, y = extended_gcd(current, value)
            old_height = max(abs(coefficient) for _, _, coefficient in selected)
            predicted = max(abs(x) * old_height, abs(y))
            candidates.append((new_gcd, predicted.bit_length(), value, cols, x, y))
        assert candidates, (current, target)
        _, _, value, cols, x, y = min(candidates)
        selected = [(d, c, coefficient * x) for d, c, coefficient in selected]
        selected.append((value, cols, y))
        current = gcd(current, value)
        used.add(value)
    assert sum(value * coefficient for value, _, coefficient in selected) == target
    return selected


def profile(D: int):
    h, labels, raw, primitive, denominators, contents = global_integer_normalizations(D)
    minors = maximal_minors(primitive)
    fitting_gcd = reduce(gcd, (value for value, _ in minors))
    raw_scale = 1
    for content in contents:
        raw_scale *= content
    raw_fitting_gcd = raw_scale * fitting_gcd
    raw_residue, _ = strip_D_smooth(raw_fitting_gcd, D)
    primitive_residue, primitive_factors = strip_D_smooth(fitting_gcd, D)
    single_units = [(value, cols) for value, cols in minors if strip_D_smooth(value, D)[0] == 1]
    certificate = greedy_bezout_certificate(minors, fitting_gcd)
    coefficient_height = max(log(max(1, abs(coefficient))) for _, _, coefficient in certificate)
    assert raw_residue > 1
    assert primitive_residue == 1
    assert not single_units
    assert raw_fitting_gcd == fitting_gcd * raw_scale
    return {
        "D": D,
        "h": h,
        "R": len(raw),
        "N": len(labels),
        "denominator_bits": tuple(x.bit_length() for x in denominators),
        "content_bits": tuple(x.bit_length() for x in contents),
        "raw_large_cofactor_bits": raw_residue.bit_length(),
        "primitive_fitting": fitting_gcd,
        "primitive_factors": primitive_factors,
        "minor_count": len(minors),
        "bezout_terms": len(certificate),
        "bezout_log_height": coefficient_height,
        "certificate": certificate,
    }


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=14)
    args = parser.parse_args()
    records = [profile(D) for D in range(5, args.through_D + 1)]
    print("D h R N denom_bits content_bits raw_cofactor_bits primitive_gcd terms bezout_logH")
    for record in records:
        print(
            record["D"], record["h"], record["R"], record["N"],
            record["denominator_bits"], record["content_bits"],
            record["raw_large_cofactor_bits"], record["primitive_fitting"],
            record["bezout_terms"], f'{record["bezout_log_height"]:.3f}',
        )
    print("PASS: raw least-denominator clearing has unavoidable large-prime row content")
    print("PASS: primitive-row saturation has D-smooth Fitting gcd in the tested range")
    print("PASS: no individual maximal minor is a D-smooth unit in the tested range")
    print("PASS: sparse exact Bezout certificates reconstruct every localized Fitting unit")


if __name__ == "__main__":
    main()
