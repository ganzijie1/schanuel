"""Checks the Q-primary Bernoulli and progression bounds in Note 963."""
import math
import sympy as sp


def vp_rational(value, prime):
    value = sp.Rational(value)

    def vp_integer(number):
        number = abs(int(number))
        result = 0
        while number and number % prime == 0:
            result += 1
            number //= prime
        return result

    return vp_integer(value.p) - vp_integer(value.q)


for Q in (5, 7, 11, 13):
    for k in range(2, 24, 2):
        for a in range(Q):
            value = Q**k * sp.bernoulli(k, sp.Rational(a, Q))
            assert vp_rational(value, Q) >= 0
            assert vp_rational(value / k, Q) >= -vp_rational(k, Q)

for Q in (5, 7, 11, 13, 17):
    for K in (4, 6, 18, 48):
        for r in range(1, 100):
            exact = sum(vp_rational(K + 6*i, Q) for i in range(r))
            bound = 0
            power = Q
            maximum = K + 6*(r - 1)
            while power <= maximum:
                bound += r // power + 1
                power *= Q
            assert exact <= bound

print("growing-level Q-primary normalization cost: passed")
