"""Construct the integral two-color selector proving a_(j,d)=d!."""

from math import factorial

from flint import fmpz_mat
from sympy import Poly, symbols, invert

from t3_primitive_selector_index import linearized


X = symbols("X")


def crt_selector(A, color, jet):
    mod0 = Poly(X ** (A + 1), X, domain="ZZ")
    mod1 = Poly((X - 1) ** (A + 1), X, domain="ZZ")
    own, other = (mod0, mod1) if color == 0 else (mod1, mod0)
    base = Poly((X - color) ** jet, X, domain="ZZ")
    idem = (other * invert(other, own)).rem(own * other)
    out = (base * idem).rem(own * other)
    assert all(c.q == 1 for c in out.all_coeffs())
    return out


def verify(A, color, jet):
    B, L, K, q = 1, 4, 2 * A + 2, max(1, A // 2)
    P = crt_selector(A, color, jet)
    full, _ = linearized(A, B, L, K, q, (color, jet))
    x = [0] * full.ncols()
    for (k,), coefficient in P.terms():
        # Unknown ordering is (m,k,h); use only (m,h)=(0,0).
        x[k * (q + 1)] = int(coefficient)
    y = full * fmpz_mat([[entry] for entry in x])
    equations = [
        (j, r, t)
        for j in range(B + 1)
        for r in range(A + 1)
        for t in range(A + q + 1)
    ]
    wanted = equations.index((color, jet, 0))
    assert all(int(y[i, 0]) == (factorial(jet) if i == wanted else 0)
               for i in range(len(equations)))
    return dict(A=A, color=color, jet=jet, degree=P.degree(), output=factorial(jet))


if __name__ == "__main__":
    for A in range(1, 9):
        for color in (0, 1):
            for jet in range(A + 1):
                verify(A, color, jet)
    print("two-color integral CRT selectors verified for 1 <= A <= 8")
