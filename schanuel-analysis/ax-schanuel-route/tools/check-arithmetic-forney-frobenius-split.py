#!/usr/bin/env python3
"""Audit the Frobenius split and saturated arithmetic Forney spectra.

For p>D and r<p, the compatible universal jet satisfies
U_r = (-1)^r (K^p-K)^r/r! modulo p in the full interpolation quotient.
This checker verifies the explicit unreduced high-window formula when
T <= pr < lambda_0, and records the p^2-saturated tail spectra.
"""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


BOCK = load("periodic_bockstein", "check-periodic-hermite-first-bockstein-rank.py")
FORNEY = load("compatible_forney", "analyze-compatible-jet-forney-spectrum.py")


def explicit_frobenius_high_row(D: int, h: int, p: int, r: int):
    """High coefficients of (-1)^r(K^p-K)^r/r! when pr<lambda_0."""
    T = BOCK.analyzer.tau(D) - h
    high, _ = BOCK.analyzer.top_matrix(D, h, p * p)
    inverse_factorial = pow(factorial(r), -1, p)
    values = {label: 0 for label in high}
    for a in range(r + 1):
        q = r + a * (p - 1)
        label = (q, 0)
        if label in values:
            values[label] = ((-1) ** a * comb(r, a) * inverse_factorial) % p
    return high, [values[label] for label in high], T


def verify_unreduced_frobenius_rows(through_D: int = 18):
    checked = 0
    for D in range(5, through_D + 1):
        h = BOCK.ceil_two_thirds(D) + 1
        T = BOCK.analyzer.tau(D) - h
        width0 = BOCK.analyzer.lengths(D)[0]
        R = BOCK.analyzer.target_rank(D, h)
        for p in BOCK.primes_between(D, T):
            high, raw = BOCK.analyzer.top_matrix(D, h, p * p)
            for r in range(1, R + 1):
                if not (T <= p * r < width0):
                    continue
                labels, expected, _ = explicit_frobenius_high_row(D, h, p, r)
                assert labels == high
                actual = [int(raw[r - 1, j]) % p for j in range(raw.ncols())]
                assert actual == expected, (D, h, p, r)
                assert actual[high.index((p * r, 0))] != 0
                checked += 1
    assert checked
    return checked


def arithmetic_spectrum(D: int, p: int):
    h = BOCK.ceil_two_thirds(D) + 1
    T = BOCK.analyzer.tau(D) - h
    labels, matrix, forced = BOCK.saturated_matrix(D, h, p)
    spectrum = FORNEY.forney_spectrum(labels, matrix)
    return h, T, forced, spectrum


def worst_spectra(through_D: int = 18):
    records = []
    for D in range(5, through_D + 1):
        h = BOCK.ceil_two_thirds(D) + 1
        T = BOCK.analyzer.tau(D) - h
        samples = []
        for p in BOCK.primes_between(D, T):
            _, _, _, spectrum = arithmetic_spectrum(D, p)
            samples.append((min(spectrum), p, spectrum))
        if samples:
            worst = min(samples)
            assert worst[0] >= T, (D, h, T, worst)
            records.append((D, h, T, worst))
    return records


def boundary_regressions():
    expected = {
        (14, 19): 57,  # 19*3=T
        (17, 41): 82,  # 41*2=T
        (18, 23): 92,  # 23*4=T
        (21, 41): 123, # 41*3=T
    }
    for (D, p), degree in expected.items():
        _, T, _, spectrum = arithmetic_spectrum(D, p)
        assert T == degree
        assert min(spectrum) == degree

    # At D=21 the three visible Frobenius boundary rows have exactly the
    # predicted one-term high support.
    for p, r, degree in ((31, 4, 124), (41, 3, 123), (43, 3, 129)):
        h = BOCK.ceil_two_thirds(21) + 1
        labels, matrix, forced = BOCK.saturated_matrix(21, h, p)
        assert not forced[r - 1]
        support = [
            (labels[j], int(matrix[r - 1, j]) % p)
            for j in range(matrix.ncols())
            if int(matrix[r - 1, j]) % p
        ]
        assert len(support) == 1, (p, r, support)
        assert support[0][0] == (degree, 0)

    # A genuine coupled resonance remains: p=73 uses rows 2 and 4 and has
    # minimum Forney degree 130 rather than a single pr boundary pivot.
    _, T, forced, spectrum = arithmetic_spectrum(21, 73)
    assert T == 123 and forced == [True, False, False, False, False]
    assert spectrum == (130, 131, 131, 132, 132)


def main():
    checked = verify_unreduced_frobenius_rows()
    records = worst_spectra()
    boundary_regressions()
    print(f"PASS: {checked} explicit Frobenius high rows agree before Newton reduction")
    print("PASS: every p^2-saturated arithmetic spectrum through D=18 stays above T")
    print("PASS: pr=T boundary pivots and the D=21,p=73 coupled resonance are reproduced")
    print("worst records:", records)


if __name__ == "__main__":
    main()
