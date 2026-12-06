#!/usr/bin/env python3
"""Verify the double-cover kappa tensor formula entry by entry."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


_PATH = Path(__file__).with_name("analyze-tanh-amplitude-smith.py")
_SPEC = importlib.util.spec_from_file_location("amplitude_smith", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_A = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_A)


def verify(L: int, prime: int, cutoff: int):
    components = _A.amplitude_components(L, prime, cutoff)
    rows, _data = _A._N.selected_rows(L)
    cols = _A._N.columns(L)
    maximum = max(q for q, _n in rows)
    tanh_coefficients = _A._N.tanh_power_coefficients(2 * L, maximum, prime)
    inverse_two = pow(2, -1, prime)
    checked = 0
    nonzero = 0
    residue_failures = 0

    def v(a: int, k: int):
        if a < 0 or k + 2 * a > maximum:
            return 0
        return pow(2, k, prime) * tanh_coefficients[k + 2 * a][k] % prime

    for h, matrix in enumerate(components):
        for column, (e, r, k, ell) in enumerate(cols):
            units = _A._N.unit_coefficients(e, r)
            unit = units[h] % prime if h < len(units) else 0
            w = r + k + ell
            m = e + k - ell
            i0 = L + w + m
            j0 = L + w - m
            scalar = unit * pow(inverse_two, k + ell, prime) % prime
            for row, (q, n) in enumerate(rows):
                i = L + q + n
                j = L + q - n
                di = i - i0 - h
                dj = j - j0 - h
                allowed = di >= 0 and dj >= 0 and di % 4 == 0 and dj % 4 == 0
                expected = 0
                if allowed:
                    expected = scalar * v(di // 4, k) * v(dj // 4, ell) % prime
                actual = int(matrix[row, column])
                assert actual == expected, (
                    L,
                    h,
                    rows[row],
                    cols[column],
                    actual,
                    expected,
                )
                checked += 1
                if actual:
                    nonzero += 1
                    if not allowed:
                        residue_failures += 1
    assert residue_failures == 0
    return {
        "L": L,
        "cutoff": cutoff,
        "entries_checked": checked,
        "nonzero_entries": nonzero,
        "residue_failures": residue_failures,
        "prime": prime,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--cutoff", type=int, default=2)
    args = parser.parse_args()
    for degree in args.degrees:
        print(verify(degree, args.prime, args.cutoff), flush=True)

