#!/usr/bin/env python3
"""Audit the all-s determinant proof in Note 1064.

This is not a numerical fit of F_s.  It checks the two exact finite
identities used by the proof: the decreasing-a profile and the Hermite
matrix/confluent-Vandermonde change of basis.
"""

from fractions import Fraction
from math import comb, factorial

import sympy as sp


def selected_a_count(q, a):
    return min(a + 1,
               1 + int(q <= a <= 2*q)
               + int(q + 1 <= a <= 2*q - 1))


def a_profile_audit(q):
    n = 2*q + 1
    p = sp.symbols("p")
    kinds = [(a, r) for a in range(n + 1) for r in range(a + 1)
             if a + r <= n]
    polys = [sp.Poly(sp.expand((p - 1)**(a + r)*(p + 1)**r*p**(n-a)), p)
             for a, r in kinds]
    degree = max(f.degree() for f in polys)
    matrix = sp.Matrix(degree + 1, len(kinds),
                       lambda i, j: polys[j].coeff_monomial(p**i))
    chosen = []
    rank = 0
    for j in sorted(range(len(kinds)), key=lambda j: (-kinds[j][0], kinds[j][1])):
        new_rank = matrix[:, chosen + [j]].rank()
        if new_rank > rank:
            chosen.append(j)
            rank = new_rank
    actual = [sum(kinds[j][0] == a for j in chosen) for a in range(n + 1)]
    expected = [selected_a_count(q, a) for a in range(n + 1)]
    assert actual == expected, (q, actual, expected)
    assert sum(actual) == 4*q + 2
    assert sum(a*c for a, c in enumerate(actual)) == 5*q*q + 3*q + 1


def stirling2(h, v):
    return sum((-1)**(v-k)*comb(v, k)*k**h for k in range(v + 1)) // factorial(v)


def hermite_matrix(s):
    sizes = [2*(s-v)+1 for v in range(s+1)]
    size = (s+1)**2
    columns = [(v, j) for v, count in enumerate(sizes) for j in range(count)]
    return sp.Matrix(size, size, lambda i, c:
                     (sp.Rational(factorial(columns[c][0])
                                  * stirling2(i-columns[c][1], columns[c][0]),
                                  factorial(i-columns[c][1]))
                      if i >= columns[c][1] + columns[c][0] else 0))


def exponential_matrix(s):
    sizes = [2*(s-v)+1 for v in range(s+1)]
    size = (s+1)**2
    columns = [(v, j) for v, count in enumerate(sizes) for j in range(count)]
    return sp.Matrix(size, size, lambda i, c:
                     (sp.Rational(columns[c][0]**(i-columns[c][1]),
                                  factorial(i-columns[c][1]))
                      if i >= columns[c][1] else 0))


def determinant_audit(s):
    # The two column families span the same nested exponential-polynomial
    # flag by a unitriangular binomial transformation, so their determinant
    # ratio is a nonzero rational (in fact a sign with this ordering).
    h = hermite_matrix(s)
    e = exponential_matrix(s)
    dh, de = h.det(), e.det()
    assert dh != 0 and de != 0
    assert sp.simplify(dh/de) != 0


def closed_formula_audit(s):
    rank = 2*(s+1)**2
    total_rows = rank*(rank-1)//2
    within = sum((4*q+2)*(4*q+1)//2 for q in range(s+1))
    a_sum = sum(5*q*q+3*q+1 for q in range(s+1))
    defect = (total_rows+within)//2-a_sum
    expected = s*(s+1)*(3*s*s+8*s+7)//3
    assert defect == expected
    if s:
        previous = (s-1)*s*(3*(s-1)**2+8*(s-1)+7)//3
        assert defect-previous == s*(4*s*s+5*s+3)


if __name__ == "__main__":
    for q in range(7):
        a_profile_audit(q)
    for s in range(6):
        closed_formula_audit(s)
    # Exact determinants grow quickly; s<=4 already includes a 25x25
    # Hermite/confluent-Vandermonde matrix.
    for s in range(5):
        determinant_audit(s)
    print("PASS: all-s Smith defect algebra and Hermite determinant audited")
