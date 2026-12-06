from fractions import Fraction


def coefficient(d: int, e: int, n: int) -> Fraction:
    answer = Fraction(0)
    for k in range(1, n // d + 1):
        remainder = n - d * k
        if remainder <= 0 or remainder % e:
            continue
        ell = remainder // e
        sign = -1 if (k + ell) % 2 else 1
        answer += Fraction(sign * 2**ell, k * ell)
    return answer


def valuation(value: Fraction, prime: int) -> int:
    numerator = value.numerator
    denominator = value.denominator
    result = 0
    while numerator and numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


pairs = [(1, 2), (1, 3), (2, 3), (3, 2), (2, 5), (3, 3)]
primes = [11, 13, 17, 19, 23, 29, 31]

for d, e in pairs:
    for prime in primes:
        first_degree = min(d, e) * prime + max(d, e)
        assert valuation(coefficient(d, e, first_degree), prime) == -1
        assert valuation(coefficient(d, e, (d + e) * prime), prime) == -2

for d, e in pairs:
    rate = Fraction(1, min(d, e)) + Fraction(1, d + e)
    print((d, e), "mandatory product rate =", rate)
