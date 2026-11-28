"""Finite checks for the T4 Euler-packet supplier exhaustion audit."""

from __future__ import annotations

from fractions import Fraction
import math

import sympy as sp


def check_along_curve_flow() -> None:
    Z, W, s = sp.symbols("Z W s")

    def D(poly: sp.Expr) -> sp.Expr:
        return sp.diff(poly, Z) + W * sp.diff(poly, W)

    for i in range(4):
        for j in range(4):
            monomial = Z**i * W**j
            translated = sp.expand((Z + s) ** i * sp.exp(j * s) * W**j)
            # Taylor coefficients of the geometric translation are D^k/k!.
            current = monomial
            for k in range(6):
                lhs = sp.diff(translated, s, k).subs(s, 0)
                assert sp.expand(lhs - current) == 0
                current = sp.expand(D(current))


def check_euler_rank_and_pascal() -> None:
    w = sp.symbols("w", nonzero=True)
    for B in range(1, 8):
        euler = sp.Matrix(B + 1, B + 1, lambda b, j: j**b * w**j)
        expected = w ** (B * (B + 1) // 2) * math.prod(
            math.factorial(k) for k in range(1, B + 1)
        )
        assert sp.expand(euler.det() - expected) == 0

        pascal = sp.Matrix(B + 1, B + 1, lambda b, j: math.comb(j, b) if b <= j else 0)
        assert pascal.det() == 1
        assert all(entry.q == 1 for entry in pascal.inv())


def check_transverse_fourier() -> None:
    # Exact character orthogonality using exponents modulo M.
    for M in range(2, 9):
        for j in range(M):
            for k in range(M):
                # Sum_a zeta^(a(j-k)) is M for equal characters and zero
                # otherwise.  Verify through the cyclotomic geometric sum.
                x = sp.symbols("x")
                difference = (j - k) % M
                geometric = sum(x ** (a * difference) for a in range(M))
                if j == k:
                    assert geometric == M
                else:
                    remainder = sp.rem(
                        sp.Poly(geometric, x),
                        sp.Poly(sp.cyclotomic_poly(M, x), x),
                    )
                    assert remainder.as_expr() == 0


def valuation(n: int, p: int) -> int:
    total = 0
    while n and n % p == 0:
        total += 1
        n //= p
    return total


def check_fixed_prime_content() -> None:
    for p in (2, 3, 5):
        for B in range(1, 15):
            determinant = math.prod(math.factorial(k) for k in range(1, B + 1))
            direct = valuation(determinant, p)
            summed = sum(valuation(math.factorial(k), p) for k in range(1, B + 1))
            assert direct == summed
            ell = 0
            modulus = 1
            while modulus <= B:
                ell += 1
                modulus *= p
            assert p**ell > B
            if ell > 0:
                assert p ** (ell - 1) <= B


def check_exponents() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    h_e = 1 + t0 + t1 - 2 * u
    assert h_e == Fraction(1, 10)
    assert h_e < t1
    assert t0 + t1 == Fraction(9, 5) > u
    assert 2 * (t0 + t1) == Fraction(18, 5) > u
    assert s0 + s1 == Fraction(97, 50) > t0 + t1
    assert 2 * t1 == Fraction(6, 5) < u


def main() -> None:
    check_along_curve_flow()
    check_euler_rank_and_pascal()
    check_transverse_fourier()
    check_fixed_prime_content()
    check_exponents()
    print("PASS: every declared grid translation is the same D-flow")
    print("PASS: the full Euler packet has irreducible rank B+1")
    print("PASS: genuine transverse Fourier nodes recover all W modes")
    print("PASS: Pascal Euler-Hasse rows are integral unimodular")
    print("PASS: 2/3-adic Euler Vandermonde content and alias bounds are exact")
    print("PASS: existing transverse/block budget 1/10 is below required 3/5")


if __name__ == "__main__":
    main()
