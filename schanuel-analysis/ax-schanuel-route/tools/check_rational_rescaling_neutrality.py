"""Exact exponent and product-formula check for rational rescaling."""
import math
import sympy as sp


def valuation(number, prime):
    result = 0
    while number % prime == 0:
        result += 1
        number //= prime
    return result


for N in range(2, 20, 2):
    exponent = N*N//2
    x = sp.symbols("x")
    for M in (2, 3, 5, 6, 10, 21):
        assert sp.expand((x/M)**exponent - x**exponent/M**exponent) == 0
        finite_log = 0.0
        for prime in (2, 3, 5, 7):
            finite_log += exponent*valuation(M, prime)*math.log(prime)
        assert abs(finite_log - exponent*math.log(M)) < 1e-10

print("rational rescaling is exactly product-formula neutral: passed")
