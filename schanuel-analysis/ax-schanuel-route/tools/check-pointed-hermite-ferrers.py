#!/usr/bin/env python3
"""Finite modular audit of the pointed Hermite--Ferrers cofactor.

This checker deliberately proves no all-page statement.  For s=1,...,5 it
constructs the decreasing-a saturated chart C_s from Note 1064 and studies
the unique top-pole line by truncated Toeplitz kernels over finite fields.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial

import sympy as sp
from flint import fmpq, fmpq_mat, nmod_mat


PRIMES = (1000003, 1000033)


def stirling2(n: int, k: int) -> int:
    return sum((-1) ** (k-j) * comb(k, j) * j**n
               for j in range(k+1)) // factorial(k)


def coefficient(kind, d: int, k: int) -> Fraction:
    """[t^k w^d] of the endpoint generator g_(a,r,v)."""
    a, r, v = kind
    answer = Fraction(0)
    for alpha in range(r+1):
        for ell in range(v, k+1):
            beta = k-r-alpha-ell
            if beta < 0 or d != a+r+alpha+beta+2*ell:
                continue
            if a == 0 and beta:
                continue
            negative_binomial = (1 if beta == 0 else
                                 (-1)**beta * comb(a+beta-1, beta))
            answer += Fraction(comb(r, alpha) * 2**(r-alpha)
                               * negative_binomial * factorial(v)
                               * stirling2(ell, v), factorial(ell))
    return answer


def mod_fraction(value: Fraction, prime: int) -> int:
    return (value.numerator % prime
            * pow(value.denominator, -1, prime) % prime)


def saturated_chart(s: int):
    """Return Note 1064's decreasing-a greedy saturated chart."""
    D = 2*s+1
    all_types = [(a, r, v) for a in range(D+1) for r in range(a+1)
                 for v in range(s+1) if a+r+2*v <= D]
    p = sp.symbols("p")
    answer = []
    for v in range(s+1):
        block = [kind for kind in all_types if kind[2] == v]
        n = D-2*v
        polys = [sp.Poly(sp.expand((p-1)**(a+r)*(p+1)**r*p**(n-a)), p)
                 for a, r, _ in block]
        degree = max(poly.degree() for poly in polys)
        matrix = sp.Matrix(degree+1, len(block), lambda i, j:
                           polys[j].coeff_monomial(p**i))
        chosen, old_rank = [], 0
        for j in sorted(range(len(block)),
                        key=lambda j: (-block[j][0], block[j][1])):
            new_rank = matrix[:, chosen+[j]].rank()
            if new_rank > old_rank:
                chosen.append(j)
                old_rank = new_rank
        assert old_rank == 2*n
        answer.extend(block[j] for j in chosen)
    assert len(answer) == 2*(s+1)**2
    return tuple(answer)


def coefficient_blocks(chart, width: int, prime: int, *, transpose=False,
                       deleted_row=None, deleted_col=None):
    n0 = len(chart)
    rows = [i for i in range(n0) if i != deleted_row]
    cols = [j for j in range(n0) if j != deleted_col]
    blocks = []
    for k in range(width):
        entries = []
        for ii, i in enumerate(rows):
            for jj, j in enumerate(cols):
                value = coefficient(chart[j], i, k)
                if value:
                    if transpose:
                        entries.append((jj, ii, mod_fraction(value, prime)))
                    else:
                        entries.append((ii, jj, mod_fraction(value, prime)))
        blocks.append(entries)
    return blocks, len(rows)


def toeplitz(blocks, n: int, width: int, prime: int):
    matrix = nmod_mat(n*width, n*width, prime)
    for k, block in enumerate(blocks[:width]):
        for q in range(width-k):
            row0, col0 = (q+k)*n, q*n
            for i, j, value in block:
                matrix[row0+i, col0+j] = value
    return matrix


def top_chain_support(chart, memory: int, prime: int, transpose=False):
    blocks, n = coefficient_blocks(chart, memory+2, prime,
                                   transpose=transpose)
    base = toeplitz(blocks, n, memory, prime)
    kernel, nullity = base.nullspace()
    projection = nmod_mat(n, nullity, prime)
    for i in range(n):
        for j in range(nullity):
            projection[i, j] = kernel[i, j]
    assert projection.rank() == 1
    support = tuple(i for i in range(n)
                    if any(projection[i, j] for j in range(nullity)))
    stable_nullities = (nullity,) + tuple(
        n*w-toeplitz(blocks, n, w, prime).rank()
        for w in (memory+1, memory+2))
    return support, stable_nullities


def minor_toeplitz_nullities(chart, deleted_row: int, deleted_col: int,
                              memory: int, prime: int):
    blocks, n = coefficient_blocks(chart, memory+2, prime,
                                   deleted_row=deleted_row,
                                   deleted_col=deleted_col)
    return tuple(n*w-toeplitz(blocks, n, w, prime).rank()
                 for w in (memory, memory+1, memory+2))


def total_defect(s: int) -> int:
    return s*(s+1)*(3*s*s+8*s+7)//3


def critical_minor_specialization_sign(chart, deleted_row: int,
                                       deleted_col: int, decimal_power: int):
    """Exact sign at one small positive rational specialization.

    This is recorded only as a sign-pattern audit.  It is not used as a
    proof that the sign equals the leading-coefficient sign for every s.
    """
    n0 = len(chart)
    rows = [i for i in range(n0) if i != deleted_row]
    cols = [j for j in range(n0) if j != deleted_col]
    t = Fraction(1, 10**decimal_power)
    powers = [t**k for k in range(n0+2*int(n0**0.5)+3)]
    matrix = fmpq_mat(n0-1, n0-1)
    for ii, i in enumerate(rows):
        for jj, j in enumerate(cols):
            value = sum((coefficient(chart[j], i, k)*powers[k]
                         for k in range(len(powers))), Fraction())
            if value:
                matrix[ii, jj] = fmpq(value.numerator, value.denominator)
    determinant = matrix.det()
    return 1 if determinant > 0 else -1 if determinant < 0 else 0


def audit_page(s: int, prime: int):
    chart = saturated_chart(s)
    rank = len(chart)
    memory = s*s+3*s+1
    right, full_nullities = top_chain_support(chart, memory, prime)
    left, transpose_nullities = top_chain_support(chart, memory, prime,
                                                  transpose=True)
    expected_col = chart.index((s, s, 0))
    expected_row = rank-1
    assert right == (expected_col,)
    assert left == (expected_row,)
    target = total_defect(s)-memory
    assert full_nullities == (total_defect(s),)*3
    assert transpose_nullities == (total_defect(s),)*3
    minor_nullities = minor_toeplitz_nullities(
        chart, expected_row, expected_col, memory, prime)
    assert minor_nullities == (target, target, target)
    return {
        "s": s, "rank": rank, "F": total_defect(s), "M": memory,
        "target": target, "deleted_row": expected_row,
        "deleted_column": expected_col,
        "deleted_type": chart[expected_col],
        "right_top_support": right, "left_top_support": left,
        "full_toeplitz_nullities": full_nullities,
        "transpose_toeplitz_nullities": transpose_nullities,
        "critical_minor_nullities": minor_nullities,
    }


if __name__ == "__main__":
    reports = {}
    for prime in PRIMES:
        reports[prime] = [audit_page(s, prime) for s in range(1, 6)]
    normalized = [[{k: v for k, v in page.items()
                    if k not in ("full_toeplitz_nullities",
                                 "transpose_toeplitz_nullities")}
                   for page in reports[p]] for p in PRIMES]
    assert normalized[0] == normalized[1]
    for page in reports[PRIMES[0]]:
        s = page["s"]
        chart = saturated_chart(s)
        signs = tuple(critical_minor_specialization_sign(
            chart, page["deleted_row"], page["deleted_column"], power)
                      for power in (5, 8))
        predicted_minor_sign = (-1)**(s*(s-1)//2)
        assert signs == (predicted_minor_sign,)*2
        page["exact_specialization_minor_signs_at_10^-5_10^-8"] = signs
        page["candidate_leading_minor_sign"] = predicted_minor_sign
        page["candidate_signed_cofactor_sign"] = (-1)**(s*(s+1)//2)
        print(page)
    print("PASS (finite modular audit): PHF critical cofactor and unique "
          "top-pole position agree for s=1,...,5 over two primes")
