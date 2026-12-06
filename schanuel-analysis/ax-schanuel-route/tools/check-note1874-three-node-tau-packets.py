#!/usr/bin/env python3
"""Exact finite audits for Note 1874; the packet bound remains conjectural."""

import argparse
from math import comb

import sympy as sp


def v2(n):
    n = abs(int(n))
    if not n:
        return 10**9
    ans = 0
    while n % 2 == 0:
        n //= 2
        ans += 1
    return ans


def derivative_data(D, x):
    a = [sp.Integer(0)] * (3 * D)
    for n in range(3 * D - 1):
        a[n + 1] = sp.expand((-1) ** n + x * sum(
            comb(n, k) * (-1) ** (n - k) * a[k]
            for k in range(n + 1)))
    b = [sp.expand(sum(comb(n, k) * a[k] * a[n - k]
                           for k in range(n + 1)))
         for n in range(3 * D)]
    return a, b


def tail_determinant(D, x):
    a, b = derivative_data(D, x)
    M = sp.Matrix(2 * D, 2 * D, lambda r, c:
                  comb(D + r, c % D) *
                  (a[D + r - c % D] if c < D
                   else b[D + r - c % D]))
    return sp.expand(M.det(method="domain-ge") / 2**D)


def small_tau_audit():
    l0, l1, l2, g = sp.symbols("l0 l1 l2 g")
    D, size = 2, 6
    V = sum(g**n / n for n in range(1, size + 1))
    cols = []
    for lam in (l0, l1, l2):
        exp = sum((lam * g)**n / sp.factorial(n) for n in range(size))
        for j in range(D):
            cols.append(sp.series(exp * V**j / sp.factorial(j),
                                  g, 0, size).removeO())
    W = sp.Matrix(size, size, lambda n, c:
                  sp.factorial(n) * sp.expand(cols[c]).coeff(g, n)).det(
                      method="domain-ge")
    Delta = (l1 - l0) * (l2 - l0) * (l2 - l1)
    tau = sp.cancel(W / Delta**D)
    assert sp.Poly(tau, l0, l1, l2).get_domain() == sp.ZZ
    assert sp.expand(tau.subs({l0: 0, l1: g, l2: 2*g}) -
                     tail_determinant(D, g)) == 0
    assert sp.expand(tau.xreplace({l0: l1, l1: l0}) - tau) == 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--extended", action="store_true")
    args = parser.parse_args()
    small_tau_audit()

    z = sp.symbols("z")
    limit = 7 if args.extended else 6
    for D in range(1, limit + 1):
        N = D * (D - 1)
        det = sp.Poly(tail_determinant(D, 2 * z), z)
        assert det.degree() == 3 * N if D > 1 else det.degree() == 0
        coeffs = {power[0]: int(coef) for power, coef in det.terms()}
        assert coeffs[0] == 2**N
        assert all(power % 2 == 0 for power in coeffs)
        for power, coef in coeffs.items():
            if power:
                assert v2(coef) >= N + 1
                assert v2(coef) >= N + 2

    print(f"PASS: Note 1874 tau packets through D={limit}")


if __name__ == "__main__":
    main()
