#!/usr/bin/env python3
"""Exact checks for Note 1953: partition, content, and complement formulas."""

from fractions import Fraction
from math import factorial


def det(a):
    a = [[Fraction(x) for x in row] for row in a]
    out = Fraction(1)
    for j in range(len(a)):
        p = next(i for i in range(j, len(a)) if a[i][j])
        if p != j:
            a[j], a[p] = a[p], a[j]
            out = -out
        v = a[j][j]
        out *= v
        for k in range(j, len(a)):
            a[j][k] /= v
        for i in range(j + 1, len(a)):
            v = a[i][j]
            for k in range(j, len(a)):
                a[i][k] -= v * a[j][k]
    return out


def partitions_in_rectangle(m, R, ceiling=None):
    if m == 0:
        yield ()
        return
    if ceiling is None:
        ceiling = R
    for first in range(ceiling, -1, -1):
        for tail in partitions_in_rectangle(m - 1, R, first):
            yield (first,) + tail


def rho(L, s, k):
    A = L + s + 1
    return Fraction(factorial(A - k - 1), factorial(A - 1)) * Fraction(2 * L, 2 * L - k)


def schur_ones(lam):
    m = len(lam)
    ans = Fraction(1)
    for i in range(m):
        for j in range(i + 1, m):
            ans *= Fraction(lam[i] - lam[j] + j - i, j - i)
    assert ans.denominator == 1
    return ans.numerator


def generalized_pochhammer(a, lam):
    ans = 1
    for i, part in enumerate(lam, start=1):
        for j in range(1, part + 1):
            ans *= a + j - i
    return ans


def original_weight(L, s, lam):
    m = len(lam)
    ans = Fraction((-1) ** sum(lam) * schur_ones(lam) ** 2)
    for i, part in enumerate(lam, start=1):
        b = m - i
        ans *= rho(L, s, b + part) / rho(L, s, b)
    return ans


def content_weight(L, s, lam):
    m = len(lam)
    B, C = 2 * L - m, L + s + 1 - m
    ans = Fraction(schur_ones(lam) ** 2)
    for i, part in enumerate(lam, start=1):
        for j in range(1, part + 1):
            c = j - i
            # The negative one-box factor in equation (2.2).
            ans *= Fraction(-(B + 1 - c), (B - c) * (C - c))
    return ans


def dual_content_weight(L, s, lam):
    m = len(lam)
    ans = Fraction((-1) ** sum(lam) * schur_ones(lam) ** 2)
    for i, part in enumerate(lam, start=1):
        for j in range(1, part + 1):
            c = j - i
            ans *= Fraction((s + m + 1 + c) * (L + m + c), L + m + 1 + c)
    return ans


def normalized_hankel(L, s, m):
    M = L - 1
    moments = []
    for d in range(2 * m - 1):
        moments.append(sum(((-1) ** k) * rho(L, s, k) * (M - k) ** d for k in range(M + 1)))
    E = ((-1) ** (m * (m - 1) // 2)) * det(
        [[moments[i + j] for j in range(m)] for i in range(m)]
    )
    baseline = Fraction(1)
    for b in range(m):
        baseline *= rho(L, s, b)
    for i in range(m):
        for j in range(i + 1, m):
            baseline *= (j - i) ** 2
    return E / baseline


def run_case(L, s, m):
    R, M = L - m, L - 1
    lhs = Fraction(0)
    dual = Fraction(0)
    for lam in partitions_in_rectangle(m, R):
        w1 = original_weight(L, s, lam)
        w2 = content_weight(L, s, lam)
        assert w1 == w2
        B, C = 2 * L - m, L + s + 1 - m
        poch = Fraction(
            generalized_pochhammer(-B - 1, lam),
            generalized_pochhammer(-B, lam) * generalized_pochhammer(-C, lam),
        )
        assert w2 == schur_ones(lam) ** 2 * poch
        lhs += w1
        dual += dual_content_weight(L, s, lam)

        comp = tuple(R - lam[m - 1 - i] for i in range(m))
        assert schur_ones(comp) == schur_ones(lam)

    # The coalescing numerator parameter is exactly the rectangular wall.
    outside = (R + 1,) + (0,) * (m - 1)
    assert generalized_pochhammer(-R, outside) == 0
    for lam in partitions_in_rectangle(m, R):
        assert generalized_pochhammer(-R, lam) != 0

    K = Fraction(1)
    for b in range(m):
        K *= rho(L, s, M - b) / rho(L, s, b)
    assert lhs == ((-1) ** (m * R)) * K * dual
    assert lhs == normalized_hankel(L, s, m)
    return lhs


def main():
    # Small independent integer parameters keep exhaustive enumeration fast.
    cases = [(5, 2, 1), (5, 2, 2), (5, 2, 3), (6, 3, 2), (6, 3, 4)]
    for case in cases:
        value = run_case(*case)
        print("L,s,m =", case, "T =", value)
    print("all exact hard-wall tau checks passed")


if __name__ == "__main__":
    main()
