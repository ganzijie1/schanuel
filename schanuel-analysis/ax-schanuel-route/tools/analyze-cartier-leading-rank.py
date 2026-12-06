#!/usr/bin/env python3
"""Rank only the genuine rho^0 Cartier layer, without higher components."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


_PATH = Path(__file__).with_name("analyze-ramified-cartier-smith.py")
_SPEC = importlib.util.spec_from_file_location("ramified_cartier", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_R = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_R)


def leading_sector(L: int, angular_parity: int):
    all_rows, _data = _R._S._N.selected_rows(L)
    all_cols = _R._S._N.columns(L)
    rows = [row for row in all_rows if row[1] % 2 == angular_parity]
    cols = [
        column
        for column in all_cols
        if (column[0] + column[2] - column[3]) % 2 == angular_parity
    ]
    assert len(rows) == len(cols)
    maximum = max(q for q, _n in rows)
    coefficients = _R.h_power_table(2 * L, maximum, 1)
    matrix = nmod_mat(len(rows), len(cols), 3)

    for column, (e, r, k, ell) in enumerate(cols):
        w = r + k + ell
        m = e + k - ell
        i0 = L + w + m
        j0 = L + w - m
        scalar = pow(2, r - k - ell, 3)
        for row, (q, n) in enumerate(rows):
            i = L + q + n
            j = L + q - n
            di = i - i0
            dj = j - j0
            if di < 0 or dj < 0 or di % 4 or dj % 4:
                continue
            value = scalar * coefficients[k][di // 4] * coefficients[ell][dj // 4]
            if value % 3:
                matrix[row, column] = value % 3
    return matrix


def profile(L: int):
    sectors = []
    for parity in (0, 1):
        matrix = leading_sector(L, parity)
        rank = matrix.rank()
        sectors.append(
            {
                "angular_parity": parity,
                "size": matrix.nrows(),
                "rank": rank,
                "nullity": matrix.ncols() - rank,
            }
        )
    return {
        "L": L,
        "sectors": sectors,
        "total_rank": sum(item["rank"] for item in sectors),
        "total_nullity": sum(item["nullity"] for item in sectors),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    args = parser.parse_args()
    for degree in args.degrees:
        print(profile(degree), flush=True)
