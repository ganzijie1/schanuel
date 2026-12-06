#!/usr/bin/env python3
"""Exact checks for Note 1464's normalized confluent jet lattice."""

from math import factorial, gcd, lgamma, log

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def matrices(profile):
    r = sum(profile)
    columns = [(j, k) for j, m in enumerate(profile) for k in range(m)]
    A = sp.Matrix([
        [
            0 if q < k else factorial(q) // factorial(q - k) * j ** (q - k)
            for j, k in columns
        ]
        for q in range(r)
    ])
    C = sp.diag(*[sp.Rational(1, factorial(q)) for q in range(r)]) * A
    return A, C


def vandermonde_factor(profile):
    out = 1
    for m in profile:
        for k in range(m):
            out *= factorial(k)
    for j in range(len(profile)):
        for h in range(j + 1, len(profile)):
            out *= (h - j) ** (profile[j] * profile[h])
    return out


def row_factorial_product(r):
    out = 1
    for q in range(r):
        out *= factorial(q)
    return out


# Arbitrary profiles: exact confluent determinant and reduced denominator.
for profile in ((1,), (2,), (1, 2), (2, 1, 1, 2), (3, 2, 1), (2, 2, 2)):
    A, C = matrices(profile)
    V = vandermonde_factor(profile)
    P = row_factorial_product(sum(profile))
    assert abs(int(A.det(method="domain-ge"))) == V
    assert abs(C.det(method="domain-ge")) == sp.Rational(V, P)
    assert int(sp.denom(C.det(method="domain-ge"))) == P // gcd(P, V)

# The gcd is essential for a general profile.
profile = (2, 1, 1, 2)
V = vandermonde_factor(profile)
P = row_factorial_product(sum(profile))
assert (P, V) == (34560, 1296)
assert P % V != 0

# Exact balanced Smith tables.
expected = {
    (1, 1): [1],
    (2, 2): [1, 1, 1, 1],
    (3, 3): [1, 1, 1, 1, 2, 2, 4, 16, 16],
    (4, 4): [
        1, 1, 1, 1, 2, 2, 2, 2, 16, 48, 48, 48,
        288, 864, 7776, 69984,
    ],
}
for (K, L), wanted in expected.items():
    A, _ = matrices((K,) * L)
    smith = smith_normal_form(A, domain=ZZ)
    diagonal = [abs(int(smith[i, i])) for i in range(A.rows)]
    assert diagonal == wanted
    product = 1
    for value in diagonal:
        product *= value
    assert product == vandermonde_factor((K,) * L)

# Rectangles through size six exhibit V | P, but the note does not assume it.
for K in range(1, 7):
    for L in range(1, 7):
        P = row_factorial_product(K * L)
        V = vandermonde_factor((K,) * L)
        assert P % V == 0

# Exact prime-valuation formula.
def vp(n, p):
    total = 0
    while n and n % p == 0:
        n //= p
        total += 1
    return total


for profile in ((2, 1, 1, 2), (3, 3, 3), (4, 4, 4, 4)):
    P = row_factorial_product(sum(profile))
    V = vandermonde_factor(profile)
    B = P // gcd(P, V)
    for p in (2, 3, 5, 7, 11, 13):
        formula = max(0, vp(P, p) - vp(V, p))
        assert vp(B, p) == formula

# Logarithmic lower coefficient tends to 1/2 in the balanced scale.
def log_superfactorial(n):
    return sum(lgamma(q + 1) for q in range(n))


ratios = []
for D in (10, 20, 40, 80):
    K = L = D + 1
    log_P_over_V = (
        log_superfactorial(K * L)
        - L * log_superfactorial(K)
        - K * K * log_superfactorial(L)
    )
    ratios.append(log_P_over_V / (D**4 * log(D)))
assert all(ratios[i + 1] < ratios[i] for i in range(len(ratios) - 1))
assert abs(ratios[-1] - 0.5) < 0.03
assert ratios[-1] > 1 / 24

print({"balanced_ratios": ratios, "general_profile": {"P": 34560, "V": 1296}})
print("determinants, reduced denominators, valuations, and Smith tables: PASS")
