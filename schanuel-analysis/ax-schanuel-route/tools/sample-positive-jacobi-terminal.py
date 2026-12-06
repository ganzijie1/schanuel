#!/usr/bin/env python3
"""Numerically stress-test terminal determinant signs for positive Jacobi weights."""

from __future__ import annotations

import argparse
import importlib.util
import math
from pathlib import Path

import numpy as np
from flint import fmpz_mat


_PATH = Path(__file__).with_name("analyze-newton-staircase.py")
_SPEC = importlib.util.spec_from_file_location("newton_staircase", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_STAIRCASE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_STAIRCASE)


def matrix_for_weights(L: int, betas: np.ndarray):
    N = 2 * L
    rows, _data = _STAIRCASE.selected_rows(L)
    columns = _STAIRCASE.columns(L)
    maximum = max(q for q, _n in rows)
    powers = np.zeros((maximum + 1, N + 1))
    powers[0, 0] = 1.0
    for power in range(maximum):
        for degree, value in enumerate(powers[power]):
            if degree < N:
                powers[power + 1, degree + 1] += value
            if degree:
                powers[power + 1, degree - 1] += value * betas[degree - 1]

    matrix = np.zeros((len(rows), len(columns)))
    for column, (e, r, k, ell) in enumerate(columns):
        units = _STAIRCASE.unit_coefficients(e, r)
        for row, (q, n) in enumerate(rows):
            value = 0.0
            for h, unit in enumerate(units):
                spectral_order = q - r - h
                if spectral_order < 0:
                    continue
                first_num = spectral_order + n - e
                if first_num % 2:
                    continue
                u = first_num // 2
                v = spectral_order - u
                if u < 0 or v < 0:
                    continue
                value += (
                    unit
                    * powers[u, k]
                    * powers[v, ell]
                    / (math.factorial(u) * math.factorial(v))
                )
            matrix[row, column] = value
    return rows, columns, matrix


def block_signs(L: int, betas: np.ndarray):
    rows, columns, matrix = matrix_for_weights(L, betas)
    result = []
    for parity in (0, 1):
        row_indices = [index for index, (_q, n) in enumerate(rows) if n % 2 == parity]
        column_indices = [
            index
            for index, (e, _r, k, ell) in enumerate(columns)
            if (e + k - ell) % 2 == parity
        ]
        block = matrix[np.ix_(row_indices, column_indices)]
        row_scale = np.maximum(np.max(np.abs(block), axis=1), 1e-300)
        scaled = block / row_scale[:, None]
        result.append(np.linalg.slogdet(scaled))
    return result


def exact_integer_block_signs(L: int, betas: list[int]):
    N = 2 * L
    rows, _data = _STAIRCASE.selected_rows(L)
    columns = _STAIRCASE.columns(L)
    maximum = max(q for q, _n in rows)
    powers = [[0] * (N + 1) for _ in range(maximum + 1)]
    powers[0][0] = 1
    for power in range(maximum):
        for degree, value in enumerate(powers[power]):
            if degree < N:
                powers[power + 1][degree + 1] += value
            if degree:
                powers[power + 1][degree - 1] += value * betas[degree - 1]

    dense = [[0] * len(columns) for _ in rows]
    for column, (e, r, k, ell) in enumerate(columns):
        units = _STAIRCASE.unit_coefficients(e, r)
        for row, (q, n) in enumerate(rows):
            value = 0
            for h, unit in enumerate(units):
                spectral_order = q - r - h
                if spectral_order < 0:
                    continue
                first_num = spectral_order + n - e
                if first_num % 2:
                    continue
                u = first_num // 2
                v = spectral_order - u
                if u < 0 or v < 0:
                    continue
                scale = math.factorial(q) // (math.factorial(u) * math.factorial(v))
                value += unit * powers[u][k] * powers[v][ell] * scale
            dense[row][column] = value

    result = []
    for parity in (0, 1):
        row_indices = [index for index, (_q, n) in enumerate(rows) if n % 2 == parity]
        column_indices = [
            index
            for index, (e, _r, k, ell) in enumerate(columns)
            if (e + k - ell) % 2 == parity
        ]
        block = fmpz_mat(
            [[dense[row][column] for column in column_indices] for row in row_indices]
        )
        determinant = block.det()
        result.append((determinant > 0) - (determinant < 0))
    return tuple(result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, default=2)
    parser.add_argument("--samples", type=int, default=20)
    parser.add_argument("--seed", type=int, default=20261129)
    parser.add_argument("--log-range", type=float, default=3.0)
    parser.add_argument("--exact-integers", action="store_true")
    parser.add_argument("--integer-max", type=int, default=20)
    parser.add_argument("--betas", nargs="*", type=int)
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)
    if args.betas:
        if len(args.betas) != 2 * args.degree:
            parser.error("--betas requires exactly 2*degree positive integers")
        print(
            f"betas={args.betas} exact_signs="
            f"{exact_integer_block_signs(args.degree, args.betas)}"
        )
        return
    sign_profiles = {}
    for sample in range(args.samples):
        if args.exact_integers:
            betas = [
                int(value)
                for value in rng.integers(1, args.integer_max + 1, 2 * args.degree)
            ]
            profile = exact_integer_block_signs(args.degree, betas)
            sign_profiles[profile] = sign_profiles.get(profile, 0) + 1
            print(f"sample={sample} betas={betas} exact_signs={profile}", flush=True)
            continue
        logs = rng.uniform(-args.log_range, args.log_range, 2 * args.degree)
        betas = np.exp(logs)
        signs = block_signs(args.degree, betas)
        profile = tuple(int(sign) for sign, _logabs in signs)
        sign_profiles[profile] = sign_profiles.get(profile, 0) + 1
        print(
            f"sample={sample} signs={profile} "
            f"logabs={[round(logabs, 3) for _sign, logabs in signs]}",
            flush=True,
        )
    print(f"profiles={sign_profiles}")


if __name__ == "__main__":
    main()
