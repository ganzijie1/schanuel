#!/usr/bin/env python3
"""Exact audits for the v=0 Hermite--Pade/Popov sectors."""

from __future__ import annotations

import argparse

import sympy as sp


z = sp.Symbol("z")


def chart(q: int) -> list[tuple[int, int]]:
    n = 2 * q + 1
    answer = [(a, 0) for a in range(n + 1)]
    for r in range(1, q + 1):
        answer.extend(((n - r, r), (n - r - 1, r)))
    return answer


def active_v0_chart(s: int) -> list[tuple[int, int]]:
    return [c for c in chart(s) if c not in ((0, 0), (1, 0))]


def numerator(q: int, column: tuple[int, int]) -> sp.Poly:
    a, r = column
    n = 2 * q + 1
    return sp.Poly(z ** (a + r) * (2 + z) ** r * (1 + z) ** (n - a), z)


def sector_matrix(s: int, A: int):
    columns = [c for c in active_v0_chart(s) if c[0] <= A]
    matrix = sp.Matrix([
        [numerator(s, c).nth(d) for c in columns]
        for d in range(A + 1)
    ]) if columns else sp.zeros(A + 1, 0)
    return columns, matrix


def polynomial_valuation(poly: sp.Poly) -> int:
    return min((degree for (degree,), value in poly.terms()
                if value), default=10**9)


def primitive(vector: sp.Matrix) -> list[int]:
    denominator = sp.ilcm(*[value.q for value in vector])
    values = [int(value * denominator) for value in vector]
    divisor = abs(sp.igcd(*values))
    values = [value // divisor for value in values]
    if next(value for value in values if value) < 0:
        values = [-value for value in values]
    return values


def audit_page(s: int) -> None:
    sector_nullity = 0
    for A in range(0, 4 * s + 2):
        columns, matrix = sector_matrix(s, A)
        rank = matrix.rank()
        expected_rank = min(len(columns), max(A - 1, 0))
        assert rank == expected_rank, (s, A, rank, expected_rank)
        kernel = matrix.nullspace()
        sector_nullity += len(kernel)

        outputs = []
        for vector in kernel:
            output = sp.Poly(sum(vector[j] * numerator(s, column).as_expr()
                                 for j, column in enumerate(columns)), z)
            assert polynomial_valuation(output) >= A + 1
            outputs.append(output)
        if outputs:
            output_matrix = sp.Matrix([
                [output.nth(d) for output in outputs]
                for d in range(A + 1, 4 * s + 2)
            ])
            assert output_matrix.rank() == len(outputs)

    assert sector_nullity == 3 * s * (s + 1)

    # The terminal sector A=4s is one-dimensional and its primitive output
    # is -z^(4s+1), up to the global sign convention.
    A = 4 * s
    columns, matrix = sector_matrix(s, A)
    kernel = matrix.nullspace()
    assert len(kernel) == 1
    values = primitive(kernel[0])
    output = sp.factor(sum(values[j] * numerator(s, c).as_expr()
                           for j, c in enumerate(columns)))
    assert output in (z ** (4 * s + 1), -z ** (4 * s + 1))
    sign = int(sp.expand(output).coeff(z, 4 * s + 1))
    print(f"s={s} v0_nullity={sector_nullity} terminal_coefficients={values} "
          f"output={sign:+d}*z^{4*s+1}/(1+z)^{2*s+1}")


def hermite_diagonal_nullity(s: int) -> int:
    """Nullity of only the lowest (tw^2)^v diagonal Hermite symbols."""
    B = s * s + 3 * s + 1
    total = 0
    for v in range(s + 1):
        q = s - v
        block = chart(q)
        if v == 0:
            block = [c for c in block if c not in ((0, 0), (1, 0))]
        max_a = max(a for a, _r in block)
        for slope in range(-max_a - v, B - v):
            columns = [c for c in block
                       if 0 <= c[0] + v + slope < B]
            cutoff = B - slope - 2 * v
            if not columns:
                continue
            if cutoff <= 0:
                rank = 0
            else:
                matrix = sp.Matrix([
                    [numerator(q, c).nth(d) for c in columns]
                    for d in range(cutoff)
                ])
                rank = matrix.rank()
            total += len(columns) - rank
    return total


def main(max_s: int) -> None:
    for s in range(1, max_s + 1):
        audit_page(s)
        diagonal = hermite_diagonal_nullity(s)
        full = s * (s + 1) * (3 * s * s + 8 * s + 7) // 3
        print(f"s={s} independent_Hermite_diagonal={diagonal} "
              f"full_kernel={full} extension_gap={full-diagonal}")
    print("PASS over Q: v=0 Pade sectors, dimensions, and terminal wall terms")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=3)
    args = parser.parse_args()
    main(args.max_s)
