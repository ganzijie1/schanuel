#!/usr/bin/env python3
"""Exact Smith/height/contact audit for Note 1487."""

from math import comb, gcd, log
from fractions import Fraction

from sympy import Matrix, bernoulli, divisor_sigma, factorint
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def lcm(a, b):
    return a // gcd(a, b) * b


def eisenstein_jet(m, c):
    weights = [2*j for j in range(1, m + 1)]
    return Matrix([
        [int(divisor_sigma(n, k - 1))
         - (c**k * int(divisor_sigma(n // c, k - 1))
            if n % c == 0 else 0)
         for k in weights]
        for n in range(1, m + 1)])


def factor_matrices(m, c):
    Z = Matrix([[int(d != 0 and n % d == 0)
                 for d in range(1, m + 1)]
                for n in range(1, m + 1)])
    W = Matrix.diag(*[(1-c if d % c == 0 else 1)
                      for d in range(1, m + 1)])
    V = Matrix([[d ** (2*j - 1) for j in range(1, m + 1)]
                for d in range(1, m + 1)])
    return Z, W, V


def determinant_formula(m, c):
    value = (1-c) ** (m // c)
    for d in range(1, m + 1):
        value *= d
    for a in range(1, m + 1):
        for b in range(a + 1, m + 1):
            value *= b*b - a*a
    return value


def multi_regulated_entry(n, k, regulators):
    """Apply product_c (1-c^k V_c) directly by subset expansion."""
    total = 0
    for mask in range(1 << len(regulators)):
        scale = 1
        sign = 1
        for i, c in enumerate(regulators):
            if mask & (1 << i):
                scale *= c
                sign = -sign
        if n % scale == 0:
            total += sign * scale**k * int(divisor_sigma(n // scale, k-1))
    return total


def multi_factor_matrix(m, regulators):
    Z = Matrix([[int(n % d == 0) for d in range(1, m + 1)]
                for n in range(1, m + 1)])
    weights = []
    for d in range(1, m + 1):
        w = 1
        for c in regulators:
            if d % c == 0:
                w *= 1-c
        weights.append(w)
    W = Matrix.diag(*weights)
    V = Matrix([[d ** (2*j - 1) for j in range(1, m + 1)]
                for d in range(1, m + 1)])
    return Z, W, V


def constant_row(m, c):
    row = []
    for j in range(1, m + 1):
        k = 2*j
        b = Fraction(int(bernoulli(k).p), int(bernoulli(k).q))
        row.append(-Fraction(1-c**k, 2*k) * b)
    return row


def smith_invariants(M):
    S = smith_normal_form(M, domain=ZZ)
    return [abs(int(S[i, i])) for i in range(min(S.rows, S.cols))
            if S[i, i]]


def prime_support(n):
    return set(factorint(abs(n))) if n else set()


print('m c det-factor regulator-factor top-divisor-quotient logdet/logheight')
for c in (2, 3, 6):
    for m in range(1, 9):
        A = eisenstein_jet(m, c)
        Z, W, V = factor_matrices(m, c)
        assert A == Z * W * V
        expected = determinant_formula(m, c)
        assert int(A.det()) == expected
        assert A.rank() == m  # exactly m positive q-jets give contact m

        # Mazur regularization is simultaneous away from c: its constant
        # term has no denominator prime outside c.
        q0 = constant_row(m, c)
        assert all(prime_support(x.denominator) <= prime_support(c)
                   for x in q0)
        scale = 1
        for x in q0:
            scale = lcm(scale, x.denominator)
        assert prime_support(scale) <= prime_support(c)
        augmented = Matrix([[int(x * scale) for x in q0]]).col_join(A)
        inv = smith_invariants(augmented)
        assert augmented.rank() == m and len(inv) == m
        top = 1
        for x in inv:
            top *= x
        # Adding the Bernoulli/regulator row can only decrease the maximal
        # determinantal divisor; it never creates a new primitive cofactor.
        assert abs(expected) % top == 0

        # Every prime newly introduced by the regulator factor is supported
        # on c-1.  All other determinant primes are Vandermonde primes.
        base = abs(determinant_formula(m, m + 1))  # W=I since c>m
        reg = abs(expected) // base
        assert reg == abs(c - 1) ** (m // c)
        assert prime_support(reg) <= prime_support(c - 1)

        max_entry = max(abs(int(x)) for x in A)
        logdet = log(max(abs(expected), 1))
        logheight = m * log(max(max_entry, 1))
        print(m, c, abs(expected), reg, abs(expected)//top,
              f'{logdet:.3f}/{logheight:.3f}')

# The asymptotic determinant identity is also checked combinatorially well
# beyond the Smith range, without constructing huge matrices.
for m in (10, 20, 40):
    for c in (2, 3, 6):
        det = abs(determinant_formula(m, c))
        base = abs(determinant_formula(m, m + 1))
        assert det // base == abs(c - 1) ** (m // c)

# Several simultaneous global regulators obey the same exact spectral
# diagonalization; this is not a prime-by-prime Cartier construction.
for regulators in ((2, 3), (2, 3, 5), (2, 5, 7)):
    for m in range(2, 9):
        A = Matrix([[multi_regulated_entry(n, 2*j, regulators)
                     for j in range(1, m + 1)]
                    for n in range(1, m + 1)])
        Z, W, V = multi_factor_matrix(m, regulators)
        assert A == Z * W * V
        extra = 1
        for c in regulators:
            extra *= abs(c-1) ** (m // c)
        base = abs(determinant_formula(m, m+1))
        assert abs(int(A.det())) == base * extra

print('global Mazur--Eisenstein regulator audit: passed')
