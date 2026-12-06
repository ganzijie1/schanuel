import math
from fractions import Fraction
from math import gcd


def agm(a: float, b: float) -> float:
    for _ in range(20):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def lcm(a: int, b: int) -> int:
    return a // gcd(a, b) * b


def valuation_integer(value: int, prime: int) -> int:
    value = abs(value)
    valuation = 0
    while value and value % prime == 0:
        value //= prime
        valuation += 1
    return valuation


def valuation(value: Fraction, prime: int) -> int:
    return valuation_integer(value.numerator, prime) - valuation_integer(
        value.denominator, prime
    )


def primes(limit: int) -> list[int]:
    result = []
    for candidate in range(2, limit + 1):
        if all(candidate % prime for prime in result if prime * prime <= candidate):
            result.append(candidate)
    return result


degree_bound = 160
l2 = [Fraction(0) for _ in range(degree_bound + 1)]
l3 = [Fraction(0) for _ in range(degree_bound + 1)]
for degree in range(1, degree_bound + 1):
    sign = (-1) ** (degree + 1)
    l2[degree] = Fraction(sign, degree)
    l3[degree] = Fraction(sign * 2**degree, degree)

f = []
for degree in range(degree_bound + 1):
    f.append(
        sum(
            (l2[index] * l3[degree - index] for index in range(degree + 1)),
            Fraction(0),
        )
    )

for prime in primes((degree_bound - 1) // 2):
    if prime == 2:
        continue
    assert valuation(f[prime + 1], prime) == -1
    assert valuation(f[2 * prime], prime) == -2

common_denominator = 1
for value in f:
    common_denominator = lcm(common_denominator, value.denominator)

required_prime_product = 1
for prime in primes(degree_bound - 1):
    if prime != 2:
        required_prime_product *= prime
        if 2 * prime <= degree_bound:
            required_prime_product *= prime
assert common_denominator % required_prime_product == 0

elliptic_k = math.pi / (2 * agm(1.0, math.sqrt(0.5)))
cover_radius = 4 * elliptic_k**2 / math.pi
deficit = 1.5 - math.log(cover_radius)
assert cover_radius < math.exp(1.5)

print(f"universal-cover radius = {cover_radius:.16f}")
print(f"logarithmic deficit = {deficit:.16f}")
print(f"multiplicative deficit = {math.exp(1.5) / cover_radius:.16f}")
print("two prime-layer valuations verified through degree", degree_bound)

