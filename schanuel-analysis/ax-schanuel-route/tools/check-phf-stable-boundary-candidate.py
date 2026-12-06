#!/usr/bin/env python3
"""Finite audit of the natural PHF-to-boundary column candidate.

This does not prove an all-s comparison.  It tests, in the exact Newton
interface of Note 1068, the source-coordinate set

    J_s={(u,(s,s,0)): B-2s <= u < B}

for s=1,2,3 over two finite fields.
"""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from math import comb, factorial

from flint import nmod_mat


PRIMES = (1000003, 1000033)


@lru_cache(None)
def stirling2(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return sum((-1)**(k-j)*comb(k, j)*j**n
               for j in range(k+1)) // factorial(k)


@lru_cache(None)
def stirling1_signed(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    row = [0]*(n+1)
    row[0] = 1
    for m in range(n):
        nxt = [0]*(n+1)
        for j in range(m+1):
            nxt[j] -= m*row[j]
            nxt[j+1] += row[j]
        row = nxt
    return row[k]


@lru_cache(None)
def t_coefficient(kind, d: int, k: int) -> Fraction:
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
                                 (-1)**beta*comb(a+beta-1, beta))
            answer += Fraction(comb(r, alpha)*2**(r-alpha)
                               * negative_binomial*factorial(v)
                               * stirling2(ell, v), factorial(ell))
    return answer


@lru_cache(None)
def newton_coefficient(kind, d: int, q: int) -> Fraction:
    return sum((t_coefficient(kind, d, k)
                * Fraction(factorial(k)*stirling1_signed(q, k), factorial(q))
                for k in range(q+1)), Fraction())


def modq(value: Fraction, prime: int) -> int:
    return value.numerator % prime * pow(value.denominator, -1, prime) % prime


def audit_page(s: int, prime: int):
    D = 2*s+1
    B = s*s+3*s+1
    cutoff = 2*s*s+10*s+2
    types = tuple((a, r, v) for a in range(D+1) for r in range(a+1)
                  for v in range((D-a-r)//2+1))
    n = B*len(types)

    def row(q: int, d: int):
        values = [0]*n
        for u in range(min(B-1, q)+1):
            k = q-u
            offset = u*len(types)
            for j, kind in enumerate(types):
                value = newton_coefficient(kind, d, k)
                if value:
                    values[offset+j] = modq(value, prime)
        return values

    old_rows = [row(q, d) for q in range(B) for d in range(cutoff)]
    old_rows += [row(q, d) for q in range(B, B+s)
                 for d in range(2, cutoff)]
    current_rows = [row(B+s, d) for d in range(2, D+1)]
    old = nmod_mat(old_rows, prime)
    current = nmod_mat(current_rows, prime)
    raw_kernel, nullity = old.nullspace()
    kernel = nmod_mat(n, nullity, prime)
    for i in range(n):
        for j in range(nullity):
            kernel[i, j] = raw_kernel[i, j]
    gram = kernel.transpose()*kernel
    assert gram.rank() == nullity
    projector = kernel*gram.inv()*kernel.transpose()
    residual = current*projector
    assert residual.rank() == 2*s

    pointed_type = types.index((s, s, 0))
    shifts = tuple(range(B-2*s, B))
    J = tuple(u*len(types)+pointed_type for u in shifts)
    raw_candidate = nmod_mat([[current[i, j] for j in J]
                              for i in range(2*s)], prime)
    candidate = nmod_mat([[residual[i, j] for j in J]
                          for i in range(2*s)], prime)
    determinant = int(candidate.det())
    assert determinant
    gamma = residual*residual.transpose()
    assert gamma == current*projector*current.transpose()
    assert gamma.det()
    return {
        "s": s,
        "prime": prime,
        "old_rank": old.rank(),
        "kernel_dimension": nullity,
        "current_rank_on_kernel": residual.rank(),
        "J_shifts": shifts,
        "J_type": (s, s, 0),
        "raw_candidate_rank_before_old_elimination": raw_candidate.rank(),
        "candidate_determinant_mod_p": determinant,
        "gram_determinant_mod_p": int(gamma.det()),
    }


if __name__ == "__main__":
    for prime in PRIMES:
        for page in range(1, 4):
            print(audit_page(page, prime), flush=True)
    print("PASS (finite candidate audit only): the last 2s shifts of "
          "(s,s,0) give a nonzero source-coordinate Gram minor for s<=3")
