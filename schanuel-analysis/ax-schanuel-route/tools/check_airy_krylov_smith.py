"""Exact finite checks for the Krylov identity and Smith layers in Note 806."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


p = 7
F = sp.diag(p, p**2)
c = sp.Matrix([[1, 1]])
K0 = sp.Matrix.vstack(c, c * F)
assert K0.det() != 0


def vp(n: int) -> int:
    n = abs(int(n))
    if n == 0:
        return 10**9
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


for n in range(7):
    KN = sp.Matrix.vstack(c * (F**n), c * (F ** (n + 1)))
    assert KN == K0 * (F**n)
    S = smith_normal_form(KN, domain=ZZ)
    exponents = sorted([vp(S[i, i]) for i in range(2)])
    # K0 contributes the fixed shift v_p(p^2-p)=1 to the second divisor.
    assert exponents == [n, 2 * n + 1]
    assert vp(KN.det()) == 3 * n + 1

print("Airy Krylov Smith checks passed")
