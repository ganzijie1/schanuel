"""Verify the exact generating-series model of the rational jet matrix."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

import sympy as sp


def load_analyzer():
    path = Path(__file__).with_name("analyze-logproduct-anchor-base-locus.py")
    spec = importlib.util.spec_from_file_location("anchor_base_locus", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load_analyzer()


def verify(degree: int, jets: int):
    basis, labels, matrix = ANALYZER.rational_matrix(degree, jets)
    t, z = sp.symbols("t z")
    positive_exp = sum((t * z) ** power / sp.factorial(power) for power in range(jets))
    negative_exp = sum((t / z) ** power / sp.factorial(power) for power in range(jets))

    for column, (i, j, first_order, second_order) in enumerate(basis):
        expression = (
            z ** (i - j)
            * (1 + t) ** (i + j)
            * (positive_exp - 1) ** first_order
            * (negative_exp - 1) ** second_order
        )
        expression = sp.series(expression, t, 0, jets).removeO().expand()
        for row, (order, exponent) in enumerate(labels):
            expected = expression.coeff(t, order).coeff(z, exponent)
            actual = sp.Rational(int(matrix[row, column].p), int(matrix[row, column].q))
            assert expected == actual, (
                (i, j, first_order, second_order),
                (order, exponent),
                expected,
                actual,
            )
    return {"degree": degree, "jets": jets, "rows": len(labels), "columns": len(basis)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, default=1)
    parser.add_argument("--jets", type=int, default=6)
    args = parser.parse_args()
    print(verify(args.degree, args.jets), flush=True)


if __name__ == "__main__":
    main()
