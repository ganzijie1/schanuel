#!/usr/bin/env python3
"""Compute the true ramified 3-adic terminal determinant via its norm."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import fmpz_mod_ctx, fmpz_mod_mat


_PATH = Path(__file__).with_name("analyze-ramified-cartier-smith.py")
_SPEC = importlib.util.spec_from_file_location("ramified_cartier", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_R = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_R)


def ramified_norm_matrix(L: int, precision: int, angular_parity: int | None = None):
    all_rows, _data = _R._S._N.selected_rows(L)
    all_cols = _R._S._N.columns(L)
    rows = [row for row in all_rows if angular_parity is None or row[1] % 2 == angular_parity]
    cols = [
        column
        for column in all_cols
        if angular_parity is None
        or (column[0] + column[2] - column[3]) % 2 == angular_parity
    ]
    assert len(rows) == len(cols)
    size = len(rows)
    maximum_a = max(q for q, _n in rows)
    modulus = 3**precision
    d_table = _R.h_power_table(2 * L, maximum_a, precision)
    inverse_two = pow(2, -1, modulus)
    context = fmpz_mod_ctx(modulus)
    result = fmpz_mod_mat(2 * size, 2 * size, context)

    for column, (e, r, k, ell) in enumerate(cols):
        w = r + k + ell
        m = e + k - ell
        i0 = L + w + m
        j0 = L + w - m
        units = _R._S._N.unit_coefficients(e, r)
        scalar = pow(inverse_two, k + ell, modulus)
        for row, (q, n) in enumerate(rows):
            i = L + q + n
            j = L + q - n
            even = 0
            odd = 0
            for h, unit in enumerate(units):
                di = i - i0 - h
                dj = j - j0 - h
                if di < 0 or dj < 0 or di % 4 or dj % 4:
                    continue
                coefficient = (
                    unit
                    * scalar
                    * d_table[k][di // 4]
                    * d_table[ell][dj // 4]
                ) % modulus
                if h % 2:
                    odd = (odd + pow(3, (h - 1) // 2, modulus) * coefficient) % modulus
                else:
                    even = (even + pow(3, h // 2, modulus) * coefficient) % modulus
            if even:
                result[row, column] = even
                result[size + row, size + column] = even
            if odd:
                result[row, size + column] = 3 * odd
                result[size + row, column] = odd
    return result, modulus


def valuation(number: int, prime: int):
    if number == 0:
        return None
    value = 0
    while number % prime == 0:
        number //= prime
        value += 1
    return value


def verify(L: int, precision: int, angular_parity: int | None = None):
    matrix, modulus = ramified_norm_matrix(L, precision, angular_parity)
    determinant = int(matrix.det())
    v = valuation(determinant, 3)
    return {
        "L": L,
        "terminal_size": matrix.nrows() // 2,
        "norm_matrix_size": matrix.nrows(),
        "3_adic_precision": precision,
        "angular_parity": angular_parity,
        "determinant_nonzero_mod_precision": determinant != 0,
        "ramified_determinant_valuation": v,
        "unit_residue_mod_3": None
        if v is None
        else (determinant // (3**v)) % 3,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2])
    parser.add_argument("--precision", type=int, default=256)
    parser.add_argument("--sectors", action="store_true")
    parser.add_argument("--angular-parity", type=int, choices=[0, 1])
    args = parser.parse_args()
    for degree in args.degrees:
        if args.angular_parity is not None:
            print(
                verify(degree, args.precision, args.angular_parity),
                flush=True,
            )
        elif args.sectors:
            sector_results = [
                verify(degree, args.precision, parity) for parity in (0, 1)
            ]
            valuations = [item["ramified_determinant_valuation"] for item in sector_results]
            print(
                {
                    "L": degree,
                    "sectors": sector_results,
                    "total_ramified_determinant_valuation": None
                    if None in valuations
                    else sum(valuations),
                },
                flush=True,
            )
        else:
            print(verify(degree, args.precision), flush=True)
