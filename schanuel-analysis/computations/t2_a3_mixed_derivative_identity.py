"""Symbolic checks for the A=3 mixed-derivative normal form.

This checks fixed local identities only; it does not enumerate B or compute
global determinants.
"""

import sympy as sp


j, m, ell, t = sp.symbols("j m ell t", nonzero=True)
K = sp.exp(ell * j * m)


def falling(n, i):
    result = 1
    for q in range(i):
        result *= n - q
    return result


def normalized_derivative(s, e):
    return sp.expand(
        sp.diff(K, j, s, m, e) / (ell ** (s + e) * K)
    )


for s in range(4):
    for e in range(7):
        forward = sum(
            sp.binomial(e, i)
            * falling(s, i)
            * ell ** (-i)
            * m ** (s - i)
            * j ** (e - i)
            for i in range(min(s, e) + 1)
        )
        assert sp.simplify(normalized_derivative(s, e) - forward) == 0

        inverse = sum(
            (-1) ** i
            * sp.binomial(e, i)
            * falling(s, i)
            * ell ** (-i)
            * normalized_derivative(s - i, e - i)
            for i in range(min(s, e) + 1)
        )
        assert sp.simplify(inverse - m**s * j**e) == 0


def truncate(poly):
    return sp.expand(sum(
        coefficient * t**degree
        for (degree,), coefficient in sp.Poly(sp.expand(poly), t).terms()
        if degree <= 3
    ))


def translate(poly, amount):
    return truncate(poly.subs(t, t + amount))


endpoint_rows = (
    (0, 0, 0, 0),
    (-1, 4, -6, 4),
    (-2, 7, -8, 2),
    (-1, 3, -3, 2),
)
for s in range(4):
    finite = translate(truncate(t**s * translate(t**3, j)), -j)
    bulk = truncate((t - j) ** s * t**3)
    endpoint = sum(
        endpoint_rows[s][r] * j ** (3 + s - r) * t**r
        for r in range(4)
    )
    assert sp.expand(finite - bulk - endpoint) == 0


z = sp.symbols("z")


def riordan(d, size):
    return sp.Matrix(size, size, lambda e, n:
        sp.binomial(d + e, e - n) * z ** (e - n) if n <= e else 0
    )


def multiplier(power, sign, size):
    if power == 0:
        return sp.eye(size)
    return sp.Matrix(size, size, lambda e, n:
        sign ** (e - n)
        * sp.binomial(power + e - n - 1, e - n)
        * z ** (e - n) if n <= e else 0
    )


size = 7
for r in range(4):
    for h in range(r + 1):
        left = riordan(r - h, size)
        right = multiplier(r, 1, size) * riordan(0, size) * multiplier(h, -1, size)
        assert left == right

for q in range(-3, 5):
    for b in range(-3, 2):
        for i in range(max(0, q - b) + 1):
            vandermonde = sum(
                sp.binomial(q, u) * sp.binomial(-b, i - u)
                for u in range(i + 1)
            )
            assert sp.simplify(vandermonde - sp.binomial(q - b, i)) == 0

# Direct factorization and its sole finite multiplier-boundary commutator.
for k in range(5):
    for a in range(2):
        for i in range(5):
            direct = sp.binomial(k - a, i)
            split = sum(
                sp.binomial(k, u) * sp.binomial(-a, i - u)
                for u in range(i + 1)
            )
            assert sp.simplify(direct - split) == 0
            finite_split = sp.binomial(k, i)  # only v=0 stays when a<=1
            boundary = sp.simplify(direct - finite_split)
            expected = (
                -sp.binomial(k - 1, i - 1)
                if a == 1 and i >= 1 else 0
            )
            assert sp.simplify(boundary - expected) == 0


print("mixed-derivative, endpoint, and Riordan-Mobius identities verified")
