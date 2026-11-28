"""Verify exact fixed-node D-jet spectral inversion over the integers."""

from __future__ import annotations

from math import factorial

import sympy as sp

Z, W, T = sp.symbols("Z W T")


def D(poly: sp.Expr) -> sp.Expr:
    return sp.diff(poly, Z) + W * sp.diff(poly, W)


def iterate(operator, poly: sp.Expr, count: int) -> sp.Expr:
    for _ in range(count):
        poly = sp.expand(operator(poly))
    return poly


def verify(A: int, B: int) -> int:
    P = sum(
        (1 + 2 * i - 3 * j + i * j) * Z**i * W**j
        for i in range(A + 1)
        for j in range(B + 1)
    )
    q = [sp.expand(iterate(D, P, k).subs(W, 2)) for k in range(B + 1)]
    r = []
    for k in range(B + 1):
        value = sum(
            (-1) ** a * sp.binomial(k, a) * sp.diff(q[k - a], Z, a)
            for a in range(k + 1)
        )
        direct = iterate(lambda f: W * sp.diff(f, W), P, k).subs(W, 2)
        assert sp.expand(value - direct) == 0
        r.append(sp.expand(value))

    clearing = 2**B * factorial(B)
    largest = 0
    for j in range(B + 1):
        lagrange = sp.prod((T - h) / (j - h) for h in range(B + 1) if h != j)
        recovered = sum(sp.expand(lagrange).coeff(T, k) * r[k] for k in range(B + 1))
        expected = 2**j * sp.Poly(P, W).coeff_monomial(W**j)
        assert sp.expand(recovered - expected) == 0
        integral = sp.Poly(sp.expand(clearing * recovered / 2**j), Z)
        assert all(coefficient.q == 1 for coefficient in integral.all_coeffs())
        largest = max(largest, *(abs(int(c)) for c in integral.all_coeffs()))
    return largest


if __name__ == "__main__":
    for case in ((2, 2), (3, 3), (5, 4), (7, 5)):
        largest = verify(*case)
        print(f"A={case[0]} B={case[1]} largest cleared coefficient={largest}")

