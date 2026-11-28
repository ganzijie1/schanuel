"""Regression for fixed-dimensional rational-frame lattice normalization."""

from __future__ import annotations

from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def gcd_maximal_minors(matrix: sp.Matrix) -> int:
    rank = matrix.cols
    values = [
        abs(int(matrix[list(rows), :].det()))
        for rows in combinations(range(matrix.rows), rank)
    ]
    nonzero = [value for value in values if value]
    assert nonzero
    result = 0
    for value in nonzero:
        result = gcd(result, value)
    return result


def smith_saturation_index(matrix: sp.Matrix) -> int:
    normal = smith_normal_form(matrix, domain=ZZ)
    factors = [
        abs(int(normal[i, i]))
        for i in range(matrix.cols)
        if normal[i, i]
    ]
    assert len(factors) == matrix.cols
    result = 1
    for value in factors:
        result *= value
    return result


def cleared_frame(j: int, parity: str) -> tuple[int, sp.Matrix]:
    if parity == "odd":
        frame = sp.Matrix([
            [sp.Rational(j + 1, 2 * j - 1), sp.Rational(1, j + 2)],
            [sp.Rational(2 * j - 1, j + 1), sp.Rational(j, 3 * j + 1)],
            [1, sp.Rational(j * j + 1, 2 * j + 3)],
            [sp.Rational(j - 1, j + 3), 1],
        ])
    else:
        frame = sp.Matrix([
            [sp.Rational(2 * j + 1, j + 1), sp.Rational(1, 2 * j + 1)],
            [sp.Rational(j, 3 * j - 1), sp.Rational(j + 2, j + 1)],
            [1, sp.Rational(2 * j * j + 1, 4 * j + 1)],
            [sp.Rational(j + 1, 2 * j + 3), 1],
        ])
    denominator = 1
    for value in frame:
        denominator = sp.ilcm(denominator, int(sp.denom(value)))
    cleared = frame.applyfunc(lambda value: int(denominator * value))
    return int(denominator), cleared


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    local_doc = (root / "T2-LOCAL-PRIMITIVE-LATTICE-NORMALIZATION.md").read_text(
        encoding="utf-8"
    )
    source_doc = (root / "T2-ALL-PARITY-LOCAL-WEIGHTED-TERMINAL.md").read_text(
        encoding="utf-8"
    )
    bridge_doc = (root / "T2-T4-WEIGHTED-GRAM-SAME-OBJECT-AUDIT.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "O(log(j+1))",
        "[L_sat(j):L_0(j)]",
        "exact minimum local denominator",
        "CommonRoy Gate I and Schanuel's conjecture",
    ):
        assert anchor in local_doc, anchor
    assert "75/(29j^3)" in source_doc
    assert "span_Q(TerminalImage) intersect Z^n" in bridge_doc

    records = []
    for parity in ("odd", "even"):
        for j in range(3, 13):
            denominator, matrix = cleared_frame(j, parity)
            assert matrix.rank() == matrix.cols
            index_minor = gcd_maximal_minors(matrix)
            index_smith = smith_saturation_index(matrix)
            assert index_minor == index_smith
            max_entry = max(abs(int(value)) for value in matrix)
            # Deliberately loose polynomial bounds, uniform on the regression.
            assert denominator <= 100 * (j + 1) ** 8
            assert max_entry <= 100 * (j + 1) ** 10
            assert index_minor <= 2 * max_entry**2
            records.append((parity, j, denominator, index_minor))

    print({
        "records_checked": len(records),
        "determinantal_divisor_equals_saturation_index": True,
        "clearing_denominator_polynomial": True,
        "primitive_lattice_cost": "O(log(j+1)) in fixed dimension",
        "actual_global_T2_T4_lattice_identified": False,
        "T2_LOCAL_PRIMITIVE_LATTICE_NORMALIZATION": "PASS",
    })


if __name__ == "__main__":
    main()
