#!/usr/bin/env python3
"""Exact checks for the finite logarithmic jet conjugacy of Note 1360."""

from __future__ import annotations

import argparse
from sympy import Matrix, Rational, eye, kronecker_product


def log_coeff(n: int):
    return Rational((-1) ** (n + 1), n) if n >= 1 else Rational(0)


def truncated_mul_log(B: int) -> Matrix:
    return Matrix(B, B, lambda r, c: log_coeff(r - c) if r > c else 0)


def shift(B: int) -> Matrix:
    return Matrix(B, B, lambda r, c: 1 if r == c + 1 else 0)


def jet_change(B: int) -> Matrix:
    # Columns are 1, X, ..., X^(B-1), computed by repeated multiplication.
    M = truncated_mul_log(B)
    columns = []
    vector = Matrix([1] + [0] * (B - 1))
    for _ in range(B):
        columns.append(vector)
        vector = M * vector
    return Matrix.hstack(*columns)


def full_log_mul(B: int) -> Matrix:
    # Keep output degrees 0,...,2B-2 for inputs of degree < B.
    return Matrix(2 * B - 1, B,
                  lambda r, c: log_coeff(r - c) if r > c else 0)


def audit(B: int):
    T = jet_change(B)
    M = truncated_mul_log(B)
    N = shift(B)
    assert T.det() == 1
    assert M * T == T * N

    T2 = kronecker_product(T, T)
    I = eye(B)
    assert kronecker_product(M, I) * T2 == T2 * kronecker_product(N, I)
    assert kronecker_product(I, M) * T2 == T2 * kronecker_product(I, N)

    overflow = full_log_mul(B)[B:2 * B - 1, :]
    transformed = overflow * T
    nonzero = sum(1 for entry in transformed if entry != 0)
    return {"B": B, "det_T": int(T.det()),
            "exit_shape": transformed.shape,
            "transformed_exit_nonzero": nonzero}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=9)
    args = parser.parse_args()
    reports = [audit(B) for B in range(2, args.maximum + 1)]
    print(reports)
    print("PASS: exact log-jet conjugacy; complexity is confined to exits")
