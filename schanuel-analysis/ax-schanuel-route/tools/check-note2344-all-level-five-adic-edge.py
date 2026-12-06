"""Audit the all-level 5-adic Legendre edge theorem."""

from fractions import Fraction
import math

import sympy as sp


def uv(a, count):
    u = [Fraction(1), Fraction(a)]
    v = [Fraction(0), Fraction(1)]
    for n in range(1, count - 1):
        u.append((a * (2 * n + 1) * u[n] - n * u[n - 1]) / (n + 1))
        v.append((a * (2 * n + 1) * v[n] - n * v[n - 1]) / (n + 1))
    return u[:count], v[:count]


def vp(integer, prime=5):
    if integer == 0:
        return 10**9
    integer = abs(integer)
    result = 0
    while integer % prime == 0:
        integer //= prime
        result += 1
    return result


def vpq(value, prime=5):
    return vp(value.numerator, prime) - vp(value.denominator, prime)


def main():
    z = sp.symbols("z")
    digit = 1 + 3 * z + 3 * z**2 + 3 * z**3 + z**4
    base = 1 - z + z**2
    assert sp.Poly(digit - base**2, z, modulus=5).is_zero
    assert sp.Poly(base**5 - (1 - z**5 + z**10), z, modulus=5).is_zero

    # Symbolically audit the Wronskian-derived logarithmic derivative.
    x = sp.symbols("x")
    us = [sp.Integer(1), x]
    vs = [sp.Integer(0), sp.Integer(1)]
    for n in range(1, 12):
        us.append(sp.cancel((x * (2 * n + 1) * us[n] - n * us[n - 1]) / (n + 1)))
        vs.append(sp.cancel((x * (2 * n + 1) * vs[n] - n * vs[n - 1]) / (n + 1)))
    for n in range(1, 12):
        lhs = sp.diff(sp.cancel(vs[n] / us[n]), x)
        rhs = sp.cancel((us[n] ** 2 - 1) / ((1 - x**2) * us[n] ** 2))
        assert sp.cancel(lhs - rhs) == 0
        quotient = sp.cancel((us[n] ** 2 - 1) / (1 - x**2))
        coefficient_denominator = int(sp.Poly(quotient, x).clear_denoms()[0])
        assert coefficient_denominator % 5 != 0

    # Exact high-level audit of the resulting edge divisibility.
    count = 201
    u3, v3 = uv(3, count)
    u2, v2 = uv(2, count)
    minimum = 10**9
    for n in range(count):
        edge = v3[n] * u2[n] + u3[n] * v2[n]
        assert vpq(edge) >= 1
        row = [u3[n] * u2[n], v3[n] * u2[n], u3[n] * v2[n], v3[n] * v2[n]]
        scale = math.lcm(*(entry.denominator for entry in row))
        cleared = scale * edge
        assert cleared.denominator == 1 and int(cleared) % 5 == 0
        minimum = min(minimum, vpq(edge))

    print("mod-5 digit polynomial:", digit)
    print("checked logarithmic-derivative identity through symbolic degree 11")
    print("checked 5-adic edge divisibility through n=200; minimum valuation =", minimum)
    print("PASS: the minimally cleared edge relation X+Y=0 mod 5 is all-level compatible")


if __name__ == "__main__":
    main()
