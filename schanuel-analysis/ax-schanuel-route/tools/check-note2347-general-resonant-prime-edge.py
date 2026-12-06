"""Exact checks for the general resonant-prime Legendre edge theorem."""

from fractions import Fraction
import math


def uv(a, count):
    u = [Fraction(1), Fraction(a)]
    v = [Fraction(0), Fraction(1)]
    for n in range(1, count - 1):
        u.append((a * (2 * n + 1) * u[n] - n * u[n - 1]) / (n + 1))
        v.append((a * (2 * n + 1) * v[n] - n * v[n - 1]) / (n + 1))
    return u[:count], v[:count]


def vp_int(integer, prime):
    if integer == 0:
        return 10**9
    integer = abs(integer)
    result = 0
    while integer % prime == 0:
        integer //= prime
        result += 1
    return result


def vp(value, prime):
    return vp_int(value.numerator, prime) - vp_int(value.denominator, prime)


def parameter(base, exponent):
    power = base**exponent
    return Fraction(power + 1, power - 1)


def audit(prime, m, n, exponent=1):
    a = parameter(2, m)
    b = parameter(3, n)
    resonance = vp(a + b, prime)
    assert resonance >= 1
    level = prime**exponent
    ua, va = uv(a, level + 1)
    ub, vb = uv(b, level + 1)
    assert vp(ua[level], prime) == vp(ub[level], prime) == 0
    assert vp(va[level], prime) == vp(vb[level], prime) == -exponent
    edge = va[level] * ub[level] + ua[level] * vb[level]
    assert vp(edge, prime) == resonance
    row = [ua[level] * ub[level], va[level] * ub[level],
           ua[level] * vb[level], va[level] * vb[level]]
    scale = math.lcm(*(entry.denominator for entry in row))
    cost = vp_int(scale, prime)
    assert cost == 2 * exponent
    assert vp(scale * edge, prime) == 2 * exponent + resonance
    return prime, m, n, level, resonance, cost, vp(scale * edge, prime)


def main():
    records = [
        audit(7, 2, 2, 1),
        audit(7, 2, 2, 2),
        audit(11, 2, 1, 1),
        audit(31, 1, 6, 1),
        audit(59, 8, 1, 1),
    ]
    print("p,m,n,level,v_p(a+b),row cost,cleared edge depth")
    for record in records:
        print(*record)
    print("PASS: general resonant primes give exactly their resonance depth after primitive normalization")


if __name__ == "__main__":
    main()
