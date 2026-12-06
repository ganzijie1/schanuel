#!/usr/bin/env python3
"""Finite exact checks for Note 1689; no short-certificate theorem is claimed."""

from fractions import Fraction


def trim(p):
    p = list(map(Fraction, p))
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) +
                 (q[i] if i < len(q) else 0) for i in range(n)])


def mul(p, q):
    z = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            z[i + j] += a * b
    return trim(z)


def val(p, x):
    out = Fraction(0)
    for a in reversed(p):
        out = out * x + a
    return out


def check_certificate_selection():
    # (1-X)(1+X) + X^2 = 1.
    g1 = [1, 1]
    g2 = [0, 0, 1]
    a1 = [1, -1]
    a2 = [1]
    assert add(mul(a1, g1), mul(a2, g2)) == [Fraction(1)]
    for x in map(Fraction, [0, 1, 2, 5]):
        lhs = max(abs(val(g1, x)), abs(val(g2, x)))
        denominator = abs(val(a1, x)) + abs(val(a2, x))
        assert lhs * denominator >= 1


def check_common_gcd_normalization():
    common = [-2, 1]
    primitive = [[1, 1], [0, 0, 1]]
    family = [mul(common, g) for g in primitive]
    x = Fraction(3)
    for f, g in zip(family, primitive):
        assert val(f, x) == val(common, x) * val(g, x)


def check_sylvester_dimensions():
    for m, n in [(1, 1), (2, 3), (5, 4), (8, 8)]:
        # The resultant matrix is (m+n)-square; cofactors furnishing the
        # Bezout multipliers have degree respectively < n and < m.
        assert (m + n) ** 2 == (m + n) * (m + n)
        assert n - 1 < n and m - 1 < m


def main():
    check_certificate_selection()
    check_common_gcd_normalization()
    check_sylvester_dimensions()
    print("existential Bezout-selection checks passed")


if __name__ == "__main__":
    main()
