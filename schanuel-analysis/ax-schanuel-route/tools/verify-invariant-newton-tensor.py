from math import comb, factorial
from fractions import Fraction


def mul(a, b, t):
    out = [Fraction(0) for _ in range(t)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j < t:
                out[i + j] += x * y
    return out


def exp_series(c, t):
    return [Fraction(c**j, factorial(j)) for j in range(t)]


def power(a, n, t):
    out = [Fraction(1)] + [Fraction(0) for _ in range(t - 1)]
    for _ in range(n):
        out = mul(out, a, t)
    return out


def check(v, t, c):
    z = exp_series(c, t)
    zinv = exp_series(-c, t)
    zm1 = z[:]
    zm1[0] -= 1
    for nu in range(-v, v + 1):
        mu = nu + v
        rhs = [Fraction(0) for _ in range(t)]
        for k in range(mu + 1):
            term = power(zm1, k, t)
            for j in range(t):
                rhs[j] += comb(mu, k) * term[j]
        rhs = mul(power(zinv, v, t), rhs, t)
        lhs = exp_series(nu * c, t)
        assert lhs == rhs, (v, t, c, nu)

    pascal = [[comb(mu, k) if k <= mu else 0
               for mu in range(2 * v + 1)]
              for k in range(2 * v + 1)]
    assert all(pascal[i][i] == 1 for i in range(2 * v + 1))
    assert all(pascal[i][j] == 0
               for i in range(2 * v + 1)
               for j in range(i))


for v in range(1, 7):
    for t in range(1, 10):
        for c in (-3, -1, 1, 2, 5):
            check(v, t, c)

print("verified 270 Laurent-frequency Newton factorizations")
