#!/usr/bin/env python3
"""Verify the closed determinant of reciprocal-factorial Hankel blocks."""

from __future__ import annotations

import argparse

import sympy as sp


def closed(size: int, offset: int):
    sign = -1 if size * (size - 1) // 2 % 2 else 1
    numerator = sp.prod(sp.factorial(j) for j in range(size))
    denominator = sp.prod(sp.factorial(offset + size + i - 1)
                          for i in range(size))
    return sp.Rational(sign) * numerator / denominator


def audit(maximum_size: int, maximum_offset: int):
    reports = []
    for size in range(1, maximum_size + 1):
        for offset in range(0, maximum_offset + 1):
            matrix = sp.Matrix(
                size, size,
                lambda i, j: sp.Rational(
                    1, sp.factorial(offset + i + j)),
            )
            assert matrix.det() == closed(size, offset)
        reports.append((size, str(closed(size, 1))))
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-size", type=int, default=9)
    parser.add_argument("--maximum-offset", type=int, default=8)
    args = parser.parse_args()
    print(audit(args.maximum_size, args.maximum_offset))
    print("PASS: every reciprocal-factorial Hankel determinant "
          "matches the closed product")
