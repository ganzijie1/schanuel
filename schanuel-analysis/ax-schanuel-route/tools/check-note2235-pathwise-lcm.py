from math import gcd
import sympy as sp


def lcm(a, b):
    return a // gcd(a, b) * b


D, V = sp.symbols("D V")
q = 1
for n in range(1, 20):
    q = lcm(q, n)
    integral = sum(
        sp.Integer(q // j) * (-1) ** (j + 1) * D**j * V ** (n - j)
        for j in range(1, n + 1)
    )
    rational = sum(
        sp.Rational((-1) ** (j + 1), j) * D**j * V ** (n - j)
        for j in range(1, n + 1)
    )
    assert sp.expand(integral - q * rational) == 0
    assert all((q // j) * j == q for j in range(1, n + 1))
    assert q <= 4**n

# A degree-d polynomial in two rational kernels is cleared by q1^d q2^d.
q1, q2, d = 12, 60, 3
z1, z2 = sp.symbols("z1 z2")
poly = 1 + z1 + 2 * z1 * z2 + z2**3
cleared = sp.expand((q1 * q2) ** d * poly.subs({z1: z1 / q1, z2: z2 / q2}))
assert all(coef.q == 1 for coef in sp.Poly(cleared, z1, z2).coeffs())

print("note2235 pathwise lcm clearing and degree-d composition verified")
