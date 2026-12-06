#!/usr/bin/env python3
"""Intrinsic shallow-endpoint symbol for pages s=1,2,3.

The columns are all actual families (a,r,v), a+r+2v<=2s+1.  We do not
choose a square chart.  The rectangular Toeplitz map to the first R_s
w-jets computes the intrinsic Q[[t]] cokernel and hence its Smith
valuations.
"""

from fractions import Fraction
from math import comb, factorial

from flint import fmpq, fmpq_mat


EXPECTED = {
    1: [0]*4 + [2, 2, 3, 5],
    2: [0]*6 + [2, 2, 3, 4, 5, 5, 6, 7, 7, 9, 9, 11],
    3: ([0]*8 + [2, 2, 3, 4, 5, 5, 6, 7, 7, 8, 9, 9, 10, 10,
                  11, 12, 12, 13, 14, 15, 15, 17, 17, 19]),
}


def stirling2(n, k):
    return sum((-1)**(k-j)*comb(k, j)*j**n for j in range(k+1)) // factorial(k)


def families(s):
    m = 2*s + 1
    return [(a, r, v) for a in range(m+1) for r in range(a+1)
            for v in range(s+1) if a+r+2*v <= m]


def coefficient(family, d, k):
    """[t^k w^d] t^r w^(a+r)(2+tw)^r(1+tw)^-a(E-1)^v."""
    a, r, v = family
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
            answer += Fraction(comb(r, alpha)*2**(r-alpha)*negative_binomial
                               * factorial(v)*stirling2(ell, v), factorial(ell))
    return answer


def cokernel_profile(s):
    cols = families(s)
    ncols = len(cols)
    nrows = 2*(s+1)**2
    stop = max(EXPECTED[s]) + 1
    blocks = [[[coefficient(col, d, k) for col in cols]
               for d in range(nrows)] for k in range(stop)]
    nullities = []
    for width in range(1, stop+1):
        matrix = fmpq_mat(nrows*width, ncols*width)
        for out_degree in range(width):
            for in_degree in range(out_degree+1):
                block = blocks[out_degree-in_degree]
                for d, row in enumerate(block):
                    for j, value in enumerate(row):
                        if value:
                            matrix[out_degree*nrows+d, in_degree*ncols+j] = \
                                fmpq(value.numerator, value.denominator)
        nullities.append(nrows*width-matrix.rank())
    counts = [nullities[0]] + [b-a for a, b in zip(nullities, nullities[1:])]
    assert counts[-1] == 0
    valuations = [0]*(nrows-counts[0])
    for exponent in range(1, len(counts)):
        valuations += [exponent]*(counts[exponent-1]-counts[exponent])
    assert valuations == EXPECTED[s]
    return {
        "all_families": ncols,
        "function_field_rank": nrows,
        "smith_valuations": valuations,
        "total_defect": sum(valuations),
        "maximum_exponent": max(valuations),
    }


def count_audit(s):
    assert len(families(s)) == 2*comb(s+3, 3)
    # Fixed v leaves n=2(s-v)+1 and a Laurent interval of length 2n.
    assert sum(2*(2*(s-v)+1) for v in range(s+1)) == 2*(s+1)**2


if __name__ == "__main__":
    for s in range(1, 4):
        count_audit(s)
    reports = {s: cokernel_profile(s) for s in range(1, 4)}
    print(reports)
    print("PASS: intrinsic full-family endpoint symbols verified for s=1,2,3")
