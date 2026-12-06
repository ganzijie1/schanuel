from fractions import Fraction
from math import log

import mpmath as mp


mp.mp.dps = 50

# Endpoint identities.
A = mp.log(mp.mpf(1) / 2)
B = mp.log(mp.mpf(3) / 4)
target = -A * B + 2 * A * A
assert mp.almosteq(target, mp.log(2) * mp.log(3))

# Exact coefficient calculation for G=2 L_2^2-L_1 L_2.
def coefficient(n: int) -> Fraction:
    l1 = [Fraction(0)] * (n + 1)
    l2 = [Fraction(0)] * (n + 1)
    for k in range(1, n + 1):
        sign = 1 if k % 2 else -1
        l1[k] = Fraction(sign, k)
        l2[k] = Fraction(sign * 2**k, k)
    square = sum(l2[k] * l2[n - k] for k in range(1, n))
    mixed = sum(l1[k] * l2[n - k] for k in range(1, n))
    return 2 * square - mixed


def valuation(q: Fraction, p: int) -> int:
    numerator = q.numerator
    denominator = q.denominator
    value = 0
    while numerator % p == 0:
        numerator //= p
        value += 1
    while denominator % p == 0:
        denominator //= p
        value -= 1
    return value


primes = [5, 7, 11, 13, 17, 19, 23, 29, 31]
for p in primes:
    assert valuation(coefficient(p + 1), p) == -1
    assert valuation(coefficient(2 * p), p) == -2

elliptic_k = mp.ellipk(mp.mpf(1) / 2)
direct_radius = 4 * elliptic_k**2 / mp.pi
modular_radius = 4 * direct_radius
direct_log_radius = mp.log(direct_radius)
modular_log_radius = mp.log(modular_radius)

assert mp.almosteq(
    (mp.log(4) + mp.mpf(3) / 2) - modular_log_radius,
    mp.mpf(3) / 2 - direct_log_radius,
)

print("A =", A)
print("B =", B)
print("target =", target)
print("X(2) cover radius =", modular_radius)
print("analytic log rate =", modular_log_radius)
print("optimistic arithmetic rate =", mp.log(4) + mp.mpf(3) / 2)
print("unchanged gap =", mp.mpf(3) / 2 - direct_log_radius)
