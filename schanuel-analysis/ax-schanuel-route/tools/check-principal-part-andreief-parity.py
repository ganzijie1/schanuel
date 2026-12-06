#!/usr/bin/env python3
"""Check the discrete Andreief factorization and its reflection obstruction.

This checker is deliberately about the rational principal-part moment
matrix.  It proves no p-adic unit assertion from real signs.
"""

from __future__ import annotations

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


top = load("top_formula", "check-periodic-hermite-top-toeplitz-formula.py")


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    n = len(matrix)
    if n == 0:
        return Fraction(1)
    answer = Fraction(0)
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        term = Fraction(-1 if inversions % 2 else 1)
        for i in range(n):
            term *= matrix[i][p[i]]
        answer += term
    return answer


def rho_table(s: int, m: int, r: int) -> dict[tuple[int, int], Fraction]:
    length = m - r
    answer = {}
    for k in range(s + 1):
        inverse = top.local_inverse(s, m, k, length)
        for ell in range(1, length + 1):
            answer[k, ell] = inverse[length - ell]
    return answer


def centered_moments(s: int, m: int, r: int, width: int) -> list[Fraction]:
    """Coefficients nu_L of H/Q in x=K-s/2 at infinity."""
    rho = rho_table(s, m, r)
    center = Fraction(s, 2)
    return [
        sum(
            rho[k, ell] / factorial(r)
            * comb(L - 1, ell - 1)
            * (Fraction(k) - center) ** (L - ell)
            for k in range(s + 1)
            for ell in range(1, min(L, m - r) + 1)
        )
        for L in range(1, width + 1)
    ]


def andreief_minor(s: int, m: int, rows: list[int], columns: list[int]) -> Fraction:
    """Cauchy--Binet sum det(A[:,S]) det(B[S,:])."""
    states = [(k, ell) for k in range(s + 1) for ell in range(1, m)]
    rho = {r: rho_table(s, m, r) for r in rows}
    center = Fraction(s, 2)
    answer = Fraction(0)
    for chosen_indices in combinations(range(len(states)), len(rows)):
        chosen = [states[i] for i in chosen_indices]
        A = []
        for r in rows:
            line = []
            for k, ell in chosen:
                a = m - r - ell
                line.append(rho[r].get((k, ell), Fraction(0)) / factorial(r) if a >= 0 else Fraction(0))
            A.append(line)
        det_a = determinant(A)
        if not det_a:
            continue
        B = [
            [comb(L - 1, ell - 1) * (Fraction(k) - center) ** (L - ell)
             if ell <= L else Fraction(0) for L in columns]
            for k, ell in chosen
        ]
        answer += det_a * determinant(B)
    return answer


def rank(matrix: list[list[Fraction]]) -> int:
    work = [row[:] for row in matrix]
    row = 0
    for column in range(len(work[0]) if work else 0):
        pivot = next((i for i in range(row, len(work)) if work[i][column]), None)
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        value = work[row][column]
        work[row] = [x / value for x in work[row]]
        for i in range(len(work)):
            if i != row and work[i][column]:
                multiple = work[i][column]
                work[i] = [x - multiple * y for x, y in zip(work[i], work[row])]
        row += 1
        if row == len(work):
            break
    return row


def prime_factors(n: int) -> set[int]:
    n = abs(n)
    answer = set()
    p = 2
    while p * p <= n:
        if n % p == 0:
            answer.add(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        answer.add(n)
    return answer


def audit_andreief_and_reflection() -> None:
    for s in range(1, 4):
        for m in range(3, 6):
            n = (s + 1) * m
            rows = list(range(1, min(3, m - 1) + 1))
            moments = {r: centered_moments(s, m, r, min(n, 8)) for r in rows}
            for r in rows:
                for L, value in enumerate(moments[r], 1):
                    if L % 2 != (n - r) % 2:
                        assert value == 0, (s, m, r, L, value)
                    assert all(p <= s + m - 1 for p in prime_factors(value.denominator))

            size = min(2, len(rows))
            selected_rows = rows[:size]
            for columns in combinations(range(1, min(n, 7) + 1), size):
                direct = determinant([
                    [moments[r][L - 1] for L in columns]
                    for r in selected_rows
                ])
                assert direct == andreief_minor(s, m, selected_rows, list(columns))


def audit_characteristic_zero_rank() -> None:
    # The proof is triangular polynomial recovery; these are exact small audits.
    for s in range(1, 4):
        for m in range(3, 7):
            n = (s + 1) * m
            rows = list(range(1, m))
            matrix = [centered_moments(s, m, r, n) for r in rows]
            assert rank(matrix) == len(rows), (s, m)


def audit_sign_obstructions() -> None:
    # Even m: s=1,m=4,n=8, odd reflection block r=1,3 and L=1,3.
    even = [[centered_moments(1, 4, r, 3)[L - 1] for L in (1, 3)]
            for r in (1, 3)]
    assert even == [[Fraction(20), Fraction(-1)],
                    [Fraction(1, 3), Fraction(1, 12)]]
    # Odd m: s=1,m=5,n=10, the same parity block.
    odd = [[centered_moments(1, 5, r, 3)[L - 1] for L in (1, 3)]
           for r in (1, 3)]
    assert odd == [[Fraction(-70), Fraction(5, 2)],
                   [Fraction(-5, 3), Fraction(-1, 12)]]

    # A negative four-entry sign product is invariant under every row/column
    # signature.  Hence neither block can be signed entrywise positive.
    for block in (even, odd):
        assert block[0][0] * block[0][1] * block[1][0] * block[1][1] < 0


def main() -> None:
    audit_andreief_and_reflection()
    audit_characteristic_zero_rank()
    audit_sign_obstructions()
    print("PASS: discrete Andreief minors and reflection parity")
    print("PASS: characteristic-zero rank and D-smooth denominators (small exact audits)")
    print("PASS: signability fails for s=1 at m=4 and m=5")


if __name__ == "__main__":
    main()
