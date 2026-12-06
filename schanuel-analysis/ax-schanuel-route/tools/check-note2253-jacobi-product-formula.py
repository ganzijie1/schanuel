from fractions import Fraction
from math import log


def qfactor(m, n, s):
    q = Fraction(1)
    for j in range(m):
        for l in range(1, s+1):
            q *= Fraction(j+l, n+m+j+l)
    return q


def prime_factors(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0)+1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0)+1
    return out


for m in range(1, 10):
    for n in (0, 2, 7):
        for s in range(1, 8):
            q = qfactor(m, n, s)
            assert 0 < q < 1
            arch = log(q.numerator)-log(q.denominator)
            vals = {}
            for p, e in prime_factors(q.numerator).items():
                vals[p] = vals.get(p, 0)-e
            for p, e in prime_factors(q.denominator).items():
                vals[p] = vals.get(p, 0)+e
            finite = sum(e*log(p) for p, e in vals.items())
            assert abs(arch+finite) < 1e-12

print("note2253 Jacobi factorial gain and finite-place repayment verified")
