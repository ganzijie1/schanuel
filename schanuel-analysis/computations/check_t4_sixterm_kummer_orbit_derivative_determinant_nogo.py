"""Exact checks for the Kummer orbit/branch determinant audit."""

from __future__ import annotations

from fractions import Fraction
import math

import sympy as sp


def hermite_mode_operator(d: int, B: int) -> tuple[sp.Expr, sp.Expr, int]:
    x = sp.symbols("x")
    S = sp.prod(x - b for b in range(B + 1))
    values = []
    for b in range(B + 1):
        derivative = sp.diff(S, x).subs(x, b)
        values.append((b, sp.Rational(1, 1) / derivative**d))
    T = sp.interpolate(values, x)
    R = sp.expand(S**d * T)
    return sp.expand(R), sp.expand(T), int(sp.degree(R, x))


def check_confluent_determinant() -> None:
    x, L = sp.symbols("x L")
    # Full symbolic determinants grow rapidly; ranks 1--4 verify the formula,
    # while the audit proves the general anti-triangular identity.
    for d in range(1, 5):
        coefficients = sp.symbols(f"a0:{d + 1}")
        q = sum(coefficients[j] * x**j for j in range(d + 1))
        matrix = sp.Matrix(
            d + 1,
            d + 1,
            lambda i, j: sp.diff(q, x, i + j).subs(x, L),
        )
        expected = (
            (-1) ** (d * (d + 1) // 2)
            * (math.factorial(d) * coefficients[d]) ** (d + 1)
        )
        assert sp.expand(matrix.det() - expected) == 0


def check_finite_differences_and_vandermonde() -> None:
    x, L, tau = sp.symbols("x L tau")
    for d in range(1, 7):
        coefficients = sp.symbols(f"c0:{d + 1}")
        q = sum(coefficients[j] * x**j for j in range(d + 1))
        difference = sum(
            (-1) ** (d - n)
            * math.comb(d, n)
            * q.subs(x, L + n * tau)
            for n in range(d + 1)
        )
        expected = math.factorial(d) * coefficients[d] * tau**d
        assert sp.expand(difference - expected) == 0

        V = sp.Matrix(d + 1, d + 1, lambda n, j: (L + n * tau) ** j)
        det_expected = tau ** (d * (d + 1) // 2) * math.prod(
            math.factorial(k) for k in range(1, d + 1)
        )
        assert sp.expand(V.det() - det_expected) == 0

        for r in range(d):
            lower = sum(
                (-1) ** (r - n)
                * math.comb(r, n)
                * (L + n * tau) ** d
                for n in range(r + 1)
            )
            assert sp.degree(sp.expand(lower), L) == d - r


def check_mode_elimination() -> None:
    x, t = sp.symbols("x t")
    for B in range(0, 4):
        for d in range(1, 5):
            R, T, order = hermite_mode_operator(d, B)
            S = sp.prod(x - b for b in range(B + 1))
            assert sp.rem(R, S**d, domain=sp.QQ) == 0
            assert order == d * (B + 1) + int(sp.degree(T, x))
            assert d * (B + 1) <= order <= d * (B + 1) + B
            for b in range(B + 1):
                for j in range(d):
                    assert sp.diff(R, x, j).subs(x, b) == 0
                assert sp.diff(R, x, d).subs(x, b) == math.factorial(d)

            # Formula (3.3) reduces the action on every arbitrary mode to
            # the derivative conditions just checked.  Verify a numerical
            # polynomial packet without expanding symbolic exponentials.
            for b in range(B + 1):
                coeffs = [sp.Integer((b + 2) * (j + 1)) for j in range(d + 1)]
                action = sum(
                    sp.diff(R, x, j).subs(x, b)
                    / math.factorial(j)
                    * math.factorial(j)
                    * coeffs[j]
                    for j in range(d + 1)
                )
                assert sp.expand(action - math.factorial(d) * coeffs[d]) == 0


def check_exponents() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    assert t0 + t1 == Fraction(9, 5)
    assert t0 + t1 > t0
    assert t0 + t1 > u
    assert 2 * rho == Fraction(6, 5) < u
    assert 2 * t0 == Fraction(12, 5) > u


def main() -> None:
    check_confluent_determinant()
    check_finite_differences_and_vandermonde()
    check_mode_elimination()
    check_exponents()
    print("PASS: confluent derivative determinant isolates the leading coefficient")
    print("PASS: d-th branch difference and branch Vandermonde are exact")
    print("PASS: order d is minimal for ordinary derivatives/differences")
    print("PASS: exact D-mode elimination order is d(B+1)+deg(T)")
    print("PASS: current mode-elimination exponent 9/5 exceeds T0 and 27/20")


if __name__ == "__main__":
    main()
