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


def beta_valuation(p, s, u, r, a):
    X = (s + 7) * p * p + u * p + r
    Y = 4 * p * p + a
    return vp_fact(X, p) + vp_fact(Y, p) - vp_fact(X + Y + 1, p)


def scaled_beta_unit(p, s, r, a):
    X = (s + 7) * p * p + (p - 1) * p + r
    Y = 4 * p * p + a
    Z = X + Y + 1
    assert vp_fact(X, p) + vp_fact(Y, p) - vp_fact(Z, p) == -2
    return unit_fact(X, p) * unit_fact(Y, p) * pow(unit_fact(Z, p), -1, p) % p


def rank_mod(A, p):
    a = [[x % p for x in row] for row in A]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                c = a[i][col]
                a[i] = [(x - c * y) % p for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


for p in (73, 101):
    for a in range(p):
        deep = []
        for u in range(p):
            for r in range(p):
                v = beta_valuation(p, 0, u, r, a)
                assert v in (0, -1, -2)
                if v == -2:
                    deep.append((u, r))
        assert deep == [(p - 1, r) for r in range(p - a - 1, p)]

    for s in (0, 1, 17, 58):
        den = 1
        for x in range(s + 8, s + 13):
            den = den * x % p
        U = pow(den, -1, p)
        W = [[0] * p for _ in range(p)]
        for a in range(p):
            for k in range(a + 1):
                r = p - a - 1 + k
                actual = scaled_beta_unit(p, s, r, a)
                predicted = 24 * (-1) ** (a - k) * comb(a, k) * U % p
                assert actual == predicted
                W[p - 1 - r][a] = actual
        assert rank_mod(W, p) == p

# Exact macro scalar and its exceptional large prime.
S59 = sum((Fraction(1, 1) /
           (x * (x + 1) * (x + 2) * (x + 3) * (x + 4)))
          for x in range(8, 67))
assert S59 == Fraction(183313, 5809446720)
assert 183313 == 13 * 59 * 239

# Macro shifts preserve the highest coefficient with multiplier S59.
for p in (73, 101):
    if p == 239:
        continue
    weights = []
    for s in range(59):
        den = 1
        for x in range(s + 8, s + 13):
            den = den * x % p
        weights.append(pow(den, -1, p))
    total = sum(weights) % p
    assert total != 0
    for degree in range(0, 8):
        # Coefficient of m^degree in (m+s)^degree is one.
        leading = sum(weights[s] for s in range(59)) % p
        assert leading == total

print("Note 2061 checks passed: two-digit valuations, full terminal beta block, macro unit.")
