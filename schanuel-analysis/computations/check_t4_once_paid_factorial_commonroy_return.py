#!/usr/bin/env python3
"""Exact finite model for an adaptive once-paid factorial scalar return."""

from __future__ import annotations

from math import factorial, gcd
from pathlib import Path

import sympy as sp

from check_t4_constant_certificate_extraction import operator_matrix


def coordinate_multiplier(depth: int, block: int) -> int:
    return 3**block * factorial(block) * factorial(depth - 1 - block)


def coordinate_extraction_row(
    a_degree: int, depth: int, block: int, coefficient: int
) -> tuple[int, sp.Matrix]:
    matrix = operator_matrix(a_degree, depth)
    multiplier = coordinate_multiplier(depth, block)
    source_index = block * (a_degree + 1) + coefficient
    row = multiplier * matrix.inv()[source_index, :]
    assert all(value.is_Integer for value in row)
    return multiplier, row


def valuation(number: int, prime: int) -> int:
    result = 0
    while number and number % prime == 0:
        result += 1
        number //= prime
    return result


def main() -> None:
    root = Path(__file__).resolve().parents[1]

    # Coordinatewise integral rows, primitive content, exact target and
    # minimal denominator of the corresponding inverse row.
    for a_degree in range(3):
        for depth in range(2, 6):
            matrix = operator_matrix(a_degree, depth)
            for block in range(depth):
                expected = coordinate_multiplier(depth, block)
                for coefficient in range(a_degree + 1):
                    multiplier, row = coordinate_extraction_row(
                        a_degree, depth, block, coefficient
                    )
                    source_index = block * (a_degree + 1) + coefficient
                    target = sp.zeros(1, matrix.cols)
                    target[0, source_index] = multiplier
                    assert multiplier == expected
                    assert row * matrix == target
                    entries = [abs(int(value)) for value in row if value]
                    assert gcd(*entries) == 1

                    denominator = 1
                    for value in matrix.inv()[source_index, :]:
                        denominator = sp.ilcm(denominator, int(sp.denom(value)))
                    assert denominator == multiplier

    # The displayed A=1,H=3 finite model.
    a_degree, depth = 1, 3
    matrix = operator_matrix(a_degree, depth)
    expected_matrix = sp.Matrix(
        [
            [1, 0, 3, 0, 9, 0],
            [0, 1, 0, 3, 0, 9],
            [0, 1, 3, 3, 18, 9],
            [0, 0, 0, 3, 0, 18],
            [0, 0, 3, 6, 36, 36],
            [0, 0, 0, 3, 0, 36],
        ]
    )
    assert matrix == expected_matrix
    multiplier, row = coordinate_extraction_row(a_degree, depth, 1, 1)
    assert multiplier == 3
    assert row == sp.Matrix([[0, 0, 0, 2, 0, -1]])

    primitive_selected = sp.Matrix([0, 0, 0, 1, 0, 0])
    doubled_selected = 2 * primitive_selected
    assert (row * matrix * primitive_selected)[0] == 3
    assert (row * matrix * doubled_selected)[0] == 6
    # The old p_(0,0) row is zero on this selected vector.
    fixed_row_target = sp.zeros(1, matrix.cols)
    fixed_row_target[0, 0] = factorial(depth - 1)
    assert (fixed_row_target * primitive_selected)[0] == 0

    # Kernel invisibility: every coordinate except (1,1) is killed by the
    # scalar return after J.
    selected_index = 3
    for index in range(matrix.cols):
        basis = sp.eye(matrix.cols)[:, index]
        returned = (row * matrix * basis)[0]
        assert returned == (3 if index == selected_index else 0)

    # Once-paid finite valuation identity for n=c*m.
    block, h_depth, coefficient_value = 2, 5, 14
    c_value = coordinate_multiplier(h_depth, block)
    integer = c_value * coefficient_value
    for prime in (2, 3, 5, 7):
        expected_v = (
            block * (1 if prime == 3 else 0)
            + valuation(factorial(block), prime)
            + valuation(factorial(h_depth - 1 - block), prime)
            + valuation(coefficient_value, prime)
        )
        assert valuation(integer, prime) == expected_v

    # Minimal same-evaluation counterexample: one controlled analytic row can
    # be zero while the adaptive returned coordinate is nonzero.
    c = 6
    tiny_model = sp.diag(1, c)
    selected = sp.Matrix([0, 1])
    analytic_read = sp.Matrix([[1, 0]])
    adaptive_read = sp.Matrix([[0, 1]])
    assert (analytic_read * tiny_model * selected)[0] == 0
    assert (adaptive_read * tiny_model * selected)[0] == c

    constant_audit = (root / "T4-CONSTANT-CERTIFICATE-EXTRACTION-AUDIT.md").read_text(
        encoding="utf-8"
    )
    prescribed = (
        root / "T4-PRESCRIBED-RESIDUE-ROY-APPROXIMATION-AUDIT.md"
    ).read_text(encoding="utf-8")
    universal = (
        root / "T4-UNIVERSAL-EXTRACTION-MULTIPLIER-SIMULATED-MULTIPLICITY-AUDIT.md"
    ).read_text(encoding="utf-8")
    assert "MINIMAL_UNIVERSAL_CONSTANT_MULTIPLIER: (H-1)!" in constant_audit
    assert "ONCE-PAID COMMONROY USE OF THAT ISOGENY: CONDITIONAL" in prescribed
    assert "FULL_BLOCK_NET_AFTER_SMITH_AND_RETURN: 0" in universal

    print("T4_ONCE_PAID_FACTORIAL_COMMONROY_RETURN=PASS")
    print("ADAPTIVE_COORDINATE_EXTRACTION=PROVED")
    print("NONZERO_INTEGER_FOR_NONZERO_PACKET_VECTOR=True")
    print("EXTRACTION_KERNEL_INVISIBLE=True")
    print("FINITE_FACTORIAL_LEDGER_ONCE_PAID=True")
    print("FULL_MOMENT_SMITH_EXTRA_GAIN=False")
    print("ROY_HALO_CONTROLS_SAME_COEFFICIENT_PACKET=False")
    print("ADAPTIVE_INTEGER_EQUALS_FIXED_OWNER_3=False")
    print("ACTUAL_SAME_OBJECT_EVALUATION_RETURN=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
