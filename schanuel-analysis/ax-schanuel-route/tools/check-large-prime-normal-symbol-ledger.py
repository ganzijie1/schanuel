#!/usr/bin/env python3
"""Checks for Note 1507: large-prime ledger and finite symbol ranks."""

from __future__ import annotations

from fractions import Fraction
from math import comb

from flint import nmod_mat
import sympy as sp


def monomials_abc(degree: int):
    return [
        (i, j, total - i - j)
        for total in range(degree + 1)
        for i in range(total + 1)
        for j in range(total - i + 1)
    ]


def log_powers(degree: int, cutoff: int):
    logarithm = [Fraction(0)] * cutoff
    for q in range(1, cutoff):
        logarithm[q] = Fraction((-1) ** (q + 1), q)
    powers = [[Fraction(0)] * cutoff for _ in range(degree + 1)]
    powers[0][0] = Fraction(1)
    for exponent in range(1, degree + 1):
        for old_degree, coefficient in enumerate(powers[exponent - 1]):
            if coefficient:
                for q in range(1, cutoff - old_degree):
                    powers[exponent][old_degree + q] += coefficient * logarithm[q]
    return powers


def jet_matrix(degree: int, cutoff: int):
    source = monomials_abc(degree)
    powers = log_powers(degree, cutoff + 1)
    rows = []
    for total in range(cutoff):
        for ub in range(total + 1):
            vc = total - ub
            row = []
            for i, j, k in source:
                value = Fraction(0)
                for r in range(i + 1):
                    db, dc = ub - j, vc - k
                    if db >= 0 and dc >= 0:
                        value += (
                            Fraction(comb(i, r) * (-1) ** (i - r))
                            * powers[i - r][db]
                            * powers[r][dc]
                        )
                row.append(sp.Rational(value.numerator, value.denominator))
            rows.append(row)
    return source, sp.Matrix(rows)


P = 1_000_003


def primes_upto(n: int) -> list[int]:
    out: list[int] = []
    for q in range(2, n + 1):
        if all(q % d for d in range(2, int(q**0.5) + 1)):
            out.append(q)
    return out


def vp_factorial(n: int, p: int) -> int:
    value = 0
    while n:
        n //= p
        value += n
    return value


def tau(degree: int) -> int:
    return ((degree + 2) ** 2) // 4


def ferrers_lengths(degree: int) -> list[int]:
    if degree % 2 == 0:
        d = degree // 2
        lengths = [(d + 1) ** 2]
        for j in range(1, d + 1):
            lengths += [(d + 1) ** 2 - j * j] * 2
        return lengths
    d = (degree - 1) // 2
    lengths = []
    for j in range(d + 1):
        lengths += [(d + 1) * (d + 2) - j * (j + 1)] * 2
    return lengths


def kernel_capacity(degree: int, cutoff: int) -> int:
    return sum(max(0, width + row - cutoff) for row, width in enumerate(ferrers_lengths(degree)))


def check_large_prime_identity() -> None:
    for degree in range(2, 201):
        cutoff = tau(degree) - 1
        R = (cutoff - 1) // (degree + 1)
        for p in primes_upto(cutoff - 1):
            if p <= degree:
                continue
            assert p * p > cutoff - 1
            layers = sum(1 for r in range(1, R + 1) if p * r < cutoff)
            assert layers == (cutoff - 1) // p
            assert layers == vp_factorial(cutoff - 1, p)


def check_ferrers_capacity() -> None:
    for degree in range(3, 501):
        terminal = tau(degree)
        target = (terminal - 2) // (degree + 1)
        depth = next(
            s for s in range(terminal) if kernel_capacity(degree, terminal - s) >= target
        )
        # A deliberately coarse uniform O(D^(2/3)) certificate.
        assert depth <= 3 * degree ** (2 / 3) + 1
        assert sum(ferrers_lengths(degree)) == comb(degree + 3, 3)
    assert kernel_capacity(22, tau(22) - 1) == 5
    assert (tau(22) - 2) // 23 == 6
    assert kernel_capacity(27, tau(27) - 1) == 6
    assert (tau(27) - 2) // 28 == 7


def mod_entry(q) -> int:
    numerator = int(q.p) % P
    denominator = int(q.q) % P
    return numerator * pow(denominator, -1, P) % P


def symbol_rank(degree: int, cutoff: int, R: int) -> tuple[int, int, int]:
    source, matrix = jet_matrix(degree, cutoff)
    rows = [[mod_entry(matrix[i, j]) for j in range(matrix.cols)] for i in range(matrix.rows)]
    A = nmod_mat(rows, P)
    rank_a = A.rank()
    index = {monomial: j for j, monomial in enumerate(source)}
    symbol_rows = []
    for r in range(1, R + 1):
        row = [0] * matrix.cols
        row[index[(r, 0, 0)]] = 1
        symbol_rows.append(row)
    stacked = nmod_mat(rows + symbol_rows, P)
    return rank_a, stacked.rank() - rank_a, matrix.cols - rank_a


def check_finite_symbol_ranks() -> None:
    records = []
    for degree in range(3, 11):
        terminal = tau(degree)
        found = None
        for depth in range(terminal):
            cutoff = terminal - depth
            R = (cutoff - 1) // (degree + 1)
            if R == 0:
                continue
            rank_a, rank_s, kernel_dim = symbol_rank(degree, cutoff, R)
            if rank_s == R:
                found = (depth, cutoff, R, kernel_dim, rank_s)
                break
        assert found is not None
        records.append((degree, *found))
    expected = [
        (3, 0, 6, 1, 2, 1),
        (4, 0, 9, 1, 1, 1),
        (5, 0, 12, 1, 2, 1),
        (6, 1, 15, 2, 5, 2),
        (7, 1, 19, 2, 6, 2),
        (8, 1, 24, 2, 5, 2),
        (9, 1, 29, 2, 6, 2),
        (10, 1, 35, 3, 5, 3),
    ]
    assert records == expected
    for record in records:
        print("finite symbol rank", record)


def main() -> None:
    check_large_prime_identity()
    check_ferrers_capacity()
    check_finite_symbol_ranks()
    print("PASS: exact p>D ledger, Ferrers capacity, and finite stacked-rank certificates")


if __name__ == "__main__":
    main()
