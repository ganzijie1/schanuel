from fractions import Fraction
from math import comb, factorial


def vp_fact(n, p):
    out = 0
    while n:
        n //= p
        out += n
    return out


def unit_fact(n, p):
    if n == 0:
        return 1
    sign = p - 1 if (n // p) % 2 else 1
    return sign * unit_fact(n // p, p) * factorial(n % p) % p


def beta_data(p, s, B, A, a0, u, r):
    X = (s + 7) * p * p + u * p + r
    Y = (B + 4) * p * p + A * p + a0
    Z = X + Y + 1
    val = vp_fact(X, p) + vp_fact(Y, p) - vp_fact(Z, p)
    unit = None
    if val == -2:
        unit = unit_fact(X, p) * unit_fact(Y, p) * pow(unit_fact(Z, p), -1, p) % p
    return val, unit


# Exhaust the two low digits once; this verifies the rectangular support
# and every tensor-Pascal unit, rather than only sampled columns.
p = 17
s = B = 0
base = factorial(4) * pow(
    factorial(s + 12) * pow(factorial(s + 7), -1, p) % p,
    -1, p) % p
for A in range(p):
    for a0 in range(p):
        for u in range(p):
            for r in range(p):
                val, unit = beta_data(p, s, B, A, a0, u, r)
                deep = u >= p - A - 1 and r >= p - a0 - 1
                assert (val == -2) == deep
                if deep:
                    K = u - (p - A - 1)
                    k = r - (p - a0 - 1)
                    predicted = (base * (-1) ** (A - K + a0 - k) *
                                 comb(A, K) * comb(a0, k)) % p
                    assert unit == predicted

# High-window factorial unit, including the largest B and s.  Here p is
# above every high digit, as required by the theorem.
p = 127
for s in (0, 3, 17, 58):
    for B in (0, 1, 7, 23, 47):
        den = 1
        for x in range(s + 8, s + B + 13):
            den = den * x % p
        W = factorial(B + 4) * pow(den, -1, p) % p
        for A, a0, K, k in ((0, 0, 0, 0), (1, 2, 1, 0),
                             (13, 29, 7, 11), (126, 126, 63, 64)):
            u = p - A - 1 + K
            r = p - a0 - 1 + k
            val, unit = beta_data(p, s, B, A, a0, u, r)
            predicted = (W * (-1) ** (A - K + a0 - k) *
                         comb(A, K) * comb(a0, k)) % p
            assert val == -2 and unit == predicted

# Check the beta-to-Hankel column transform and Selberg determinant formula
# exactly in small sizes.
def det_fraction(A):
    a = [row[:] for row in A]
    out = Fraction(1)
    n = len(a)
    for k in range(n):
        pivot = next(i for i in range(k, n) if a[i][k])
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            out = -out
        q = a[k][k]
        out *= q
        for j in range(k, n):
            a[k][j] /= q
        for i in range(k + 1, n):
            q = a[i][k]
            for j in range(k, n):
                a[i][j] -= q * a[k][j]
    return out


for m in range(1, 7):
    W = [[Fraction(factorial(s + 7) * factorial(B + 4),
                   factorial(s + B + 12))
          for B in range(m)] for s in range(m)]
    H = [[Fraction(factorial(s + k + 7) * factorial(4),
                   factorial(s + k + 12))
          for k in range(m)] for s in range(m)]
    selberg = Fraction(1, factorial(m))
    for q in range(m):
        selberg *= Fraction(factorial(q + 7) * factorial(q + 4) * factorial(q + 1),
                            factorial(m + q + 11))
    assert det_fraction(H) == selberg
    assert det_fraction(W) == (-1) ** (m * (m - 1) // 2) * selberg

# For m=48 all factors are units at every p>118.
assert 48 + 47 + 11 == 106
for p in (127, 131):
    det_mod = pow(factorial(48), -1, p)
    for q in range(48):
        det_mod = (det_mod * factorial(q + 7) * factorial(q + 4) *
                   factorial(q + 1) * pow(factorial(48 + q + 11), -1, p)) % p
    assert det_mod != 0

print("Note 2062 checks passed: full beta tensor, high windows, fixed Gram factor.")
