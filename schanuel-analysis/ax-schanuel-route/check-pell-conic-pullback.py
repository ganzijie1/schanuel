from fractions import Fraction

import mpmath as mp
import sympy as sp


mp.mp.dps = 50
t, u = sp.symbols("t u")
phi = -4 * t * (t - 1) * (t - 2) / (t**2 - 2) ** 2

assert sp.simplify(
    sp.diff(phi, t)
    - 4 * (t**2 - 4 * t + 2) * (t**2 - 2 * t + 2) / (t**2 - 2) ** 3
) == 0
assert sp.simplify(
    phi + 1 - (t**2 - 2 * t + 2) ** 2 / (t**2 - 2) ** 2
) == 0
assert sp.simplify(
    phi
    + sp.Rational(1, 2)
    - (t**2 - 4 * t + 2) ** 2 / (2 * (t**2 - 2) ** 2)
) == 0
assert sp.diff(phi, t).subs(t, 2) == -2

endpoint_polynomial = sp.Poly(
    u**4 + 12 * u**3 + 32 * u**2 + 24 * u + 4, u
)
assert endpoint_polynomial.is_irreducible
assert endpoint_polynomial.TC() == 4
roots = [complex(root) for root in sp.nroots(endpoint_polynomial.as_expr(), n=50)]
assert all(abs(root.imag) < 1e-12 for root in roots)


def log_quadratic(a: Fraction, b: Fraction, size: int) -> list[Fraction]:
    inverse = [Fraction(0)] * size
    inverse[0] = Fraction(1)
    for n in range(1, size):
        inverse[n] = -a * inverse[n - 1]
        if n >= 2:
            inverse[n] -= b * inverse[n - 2]
    derivative = [Fraction(0)] * (size - 1)
    for n in range(size - 1):
        derivative[n] = a * inverse[n]
        if n >= 1:
            derivative[n] += 2 * b * inverse[n - 1]
    result = [Fraction(0)] * size
    for n in range(1, size):
        result[n] = derivative[n - 1] / n
    return result


size = 100
log_a = log_quadratic(Fraction(1), Fraction(1, 2), size)
log_d = log_quadratic(Fraction(2), Fraction(1, 2), size)
log_s = log_quadratic(Fraction(0), Fraction(-1, 2), size)
L1 = [2 * (log_a[n] - log_d[n]) for n in range(size)]
L2 = [2 * (log_s[n] - log_d[n]) for n in range(size)]
C = [Fraction(0)] * size
for n in range(2, size):
    C[n] = sum(L1[k] * L2[n - k] for k in range(1, n))


def valuation(value: Fraction, prime: int) -> int:
    numerator = value.numerator
    denominator = value.denominator
    answer = 0
    while numerator and numerator % prime == 0:
        numerator //= prime
        answer += 1
    while denominator % prime == 0:
        denominator //= prime
        answer -= 1
    return answer


for prime in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
    assert valuation(C[prime + 1], prime) == -1
    assert valuation(C[2 * prime], prime) == -2

elliptic_k = mp.ellipk(mp.mpf(1) / 2)
direct_radius = 4 * elliptic_k**2 / mp.pi
direct_log_radius = mp.log(direct_radius)
average_log_radius = direct_log_radius - mp.mpf(3) / 2 * mp.log(2)

root_abs_product = mp.fprod(abs(root.real) for root in roots)
assert abs(root_abs_product - 4) < mp.mpf("1e-12")

print("endpoint conjugates =", [root.real for root in roots])
print("endpoint norm =", root_abs_product)
print("cover radius at t=2 =", direct_radius / 2)
print("average normalized log-radius =", average_log_radius)
print("odd-prime denominator floor =", mp.mpf(3) / 2)
