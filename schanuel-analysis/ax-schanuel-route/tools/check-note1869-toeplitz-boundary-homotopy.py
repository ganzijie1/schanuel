#!/usr/bin/env python3
"""Exact finite audits for Note 1869; the all-D congruence remains open."""

from math import comb, factorial

import sympy as sp


def v2(q):
    q = sp.Rational(q)
    n, d = abs(int(q.p)), int(q.q)
    ans = 0
    while n and n % 2 == 0:
        n //= 2
        ans += 1
    while d % 2 == 0:
        d //= 2
        ans -= 1
    return ans


def data(N, x=2):
    a = [sp.Integer(0)] * N
    for n in range(N - 1):
        a[n + 1] = sp.expand((-1) ** n + x * sum(
            comb(n, k) * (-1) ** (n - k) * a[k]
            for k in range(n + 1)))
    b = [sp.expand(sum(comb(n, k) * a[k] * a[n - k]
                           for k in range(n + 1))) for n in range(N)]
    return a, b


def full_jet(D, x):
    a, b = data(3 * D, x)
    return sp.Matrix(3 * D, 3 * D, lambda n, c:
        int(n == c % D) if c < D else
        (comb(n, c % D) *
         (a[n - c % D] if c < 2 * D else
          b[n - c % D] / 2)
         if n >= c % D else 0))


def toeplitz_blocks(D):
    a, _ = data(3 * D, 2)
    c = [sp.Rational(a[n], factorial(n)) for n in range(3 * D)]
    L = sp.Matrix(D, D, lambda r, j: c[r - j] if r >= j else 0)
    H1 = sp.Matrix(D, D, lambda r, j: c[D + r - j])
    H2 = sp.Matrix(D, D, lambda r, j: c[2 * D + r - j])
    return L, H1, H2


def main():
    # Exact T^2 block algebra and full-rank failure of the naive shortcut.
    for D in range(1, 8):
        L, H1, H2 = toeplitz_blocks(D)
        B = H1 * L + L * H1
        E = H2 * L + H1 * H1 + L * H2
        S = E - H2 * H1.inv() * B
        R = H1 + L * H2 * H1.inv() - H2 * H1.inv() * L
        assert S == R * H1
        if D >= 2:
            assert (L * (H2 * H1.inv()) -
                    (H2 * H1.inv()) * L).rank() == D

    # The parameter recurrence, evenness, the failed content claim, and the
    # surviving x=2z congruence in the first symbolic cases.
    x, z = sp.symbols("x z")
    expected_q2 = x**6 + sp.Rational(9, 4) * x**4 + 6 * x**2 + 1
    for D in range(1, 4):
        det = sp.expand(full_jet(D, x).det(method="domain-ge"))
        assert sp.expand(det.subs(x, -x) - det) == 0
        q = sp.Poly(sp.expand(det / 2 ** (D * (D - 1))), x)
        assert q.eval(0) in (1, -1)
        q2 = sp.Poly(sp.expand(q.as_expr().subs(x, 2 * z)), z)
        assert all(coef.q == 1 for coef in q2.all_coeffs())
        assert all(int(coef) % 2 == 0
                   for (power,), coef in q2.terms() if power > 0)
        if D == 2:
            assert q.as_expr() == expected_q2
            assert any(coef.q != 1 for coef in q.all_coeffs())

    # Direct comparison of degenerate and actual lattices fails at D=3.
    K0 = full_jet(3, 0)
    K2 = full_jet(3, 2)
    U = K0.inv() * K2 - sp.eye(9)
    assert U[1, 8] == sp.Rational(-315, 4)
    assert min(v2(q) for q in U if q) == -2

    print("PASS: Note 1869 Toeplitz factorization and homotopy audits")


if __name__ == "__main__":
    main()
