#!/usr/bin/env python3
"""Exact adjacent-rescue minors and Bezout certificates at D=45,p=59.

The matrix is the canonical [0,p-1] integer lift of the fully Newton-reduced,
first-Bockstein-saturated F_p matrix.  The integer gcd is a finite local
certificate for this lift, not the global characteristic-zero Fitting gcd.
"""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from math import gcd
from pathlib import Path

from flint import fmpz_mat


HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location(
    "D45_p59_mixed", HERE / "check-mixed-frobenius-krylov-popov.py"
)
MIXED = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MIXED)


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    old_r, r = abs(a), abs(b)
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s * (1 if a >= 0 else -1), old_t * (1 if b >= 0 else -1)


def main() -> None:
    D, p = 45, 59
    common = [
        (549, 3), (551, 1), (548, 3), (549, 2), (550, 1),
        (551, 0), (545, 5), (547, 3), (548, 2), (549, 1),
    ]
    diagonal = [(544 + j, 5 - j) for j in range(6)]
    labels, rows, forced = MIXED.newton_high_rows(D, p)
    assert forced == [True] * 9 + [False, False]
    index = {label: j for j, label in enumerate(labels)}

    determinants = []
    for last in diagonal:
        matrix = fmpz_mat(
            [
                [int(row[index[column]]) for column in common + [last]]
                for row in rows
            ]
        )
        determinants.append(int(matrix.det()))

    expected = [
        381087079409886624,
        567356292692017284,
        -392189786020653588,
        -516047549284090404,
        195689525431513476,
        -377285907202543668,
    ]
    assert determinants == expected
    assert [value % p for value in determinants] == [0, 21, 54, 20, 15, 0]

    full_gcd = 0
    for value in determinants:
        full_gcd = gcd(full_gcd, abs(value))
    assert full_gcd == 12
    assert all(
        gcd(*(abs(value) for value in determinants[j:j + 3])) == 12
        for j in range(4)
    )

    g, a, b = extended_gcd(determinants[0], determinants[1])
    assert (g, a, b) == (12, 9024216672219549, -6061468639504421)
    assert a * determinants[0] + b * determinants[1] == 12

    print("PASS: the six adjacent D=45,p=59 rescue minors have gcd 12")
    print("PASS: every sliding three-minor window has the same gcd 12")
    print("PASS: the generic and first rescue minors have an exact two-term Bezout certificate for 12")


if __name__ == "__main__":
    main()
