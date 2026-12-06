"""Check that the apparent 5^r Bockstein depth repays its denominator cost."""

from fractions import Fraction
import math


def uv(a, count):
    u = [Fraction(1), Fraction(a)]
    v = [Fraction(0), Fraction(1)]
    for n in range(1, count - 1):
        u.append((a * (2 * n + 1) * u[n] - n * u[n - 1]) / (n + 1))
        v.append((a * (2 * n + 1) * v[n] - n * v[n - 1]) / (n + 1))
    return u[:count], v[:count]


def vp_int(integer, prime=5):
    if integer == 0:
        return 10**9
    integer = abs(integer)
    result = 0
    while integer % prime == 0:
        integer //= prime
        result += 1
    return result


def vp(value, prime=5):
    return vp_int(value.numerator, prime) - vp_int(value.denominator, prime)


def main():
    maximum = 5**4
    u3, v3 = uv(3, maximum + 1)
    u2, v2 = uv(2, maximum + 1)
    records = []
    for exponent in range(1, 5):
        n = 5**exponent
        assert vp(u3[n]) == vp(u2[n]) == 0
        assert vp(v3[n]) == vp(v2[n]) == -exponent
        edge = v3[n] * u2[n] + u3[n] * v2[n]
        assert vp(edge) == 1
        row = [u3[n] * u2[n], v3[n] * u2[n], u3[n] * v2[n], v3[n] * v2[n]]
        scale = math.lcm(*(entry.denominator for entry in row))
        scale_valuation = vp_int(scale)
        assert scale_valuation == 2 * exponent
        cleared_valuation = vp(scale * edge)
        assert cleared_valuation == 2 * exponent + 1
        assert cleared_valuation - scale_valuation == 1
        records.append((n, -exponent, scale_valuation, cleared_valuation, 1))

    print("n, v5(v_n), row denominator cost, cleared edge depth, net depth")
    for record in records:
        print(*record)
    print("PASS: every tested 5-power lift has exactly one net primitive factor 5")


if __name__ == "__main__":
    main()
