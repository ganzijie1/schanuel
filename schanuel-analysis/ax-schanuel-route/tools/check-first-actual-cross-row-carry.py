#!/usr/bin/env python3
"""Exact checker for Note 1767's first actual Hermite carry."""

from __future__ import annotations

import sympy as s


t, alpha, b, U, V = s.symbols("t alpha b U V")


def build_diagonal_weight_two():
    S1 = s.Matrix([
        [t+1/(b-1), -1/(b-1)],
        [b/(b-1), t-b/(b-1)],
    ])
    p0 = S1.subs(t, alpha)*s.Matrix([1, U])
    p1 = S1.subs(t, alpha+1)*s.Matrix([1, b*U])
    pivot = s.Matrix.hstack(p0, p1)
    Qhat = pivot*s.diag(t-alpha, t-alpha-1)*pivot.adjugate()
    S2 = (Qhat*S1).applyfunc(s.factor)

    h0 = S2.subs(t, 2*alpha)*s.Matrix([1, V])
    h1 = S2.subs(t, 2*alpha+1)*s.Matrix([1, b*V])
    determinant = s.det(s.Matrix.hstack(h0, h1))
    numerator, denominator = s.together(determinant).as_numer_denom()
    assert s.factor(denominator-(b-1)**2) == 0
    polynomial = s.Poly(s.expand(numerator), U, V)
    c20 = s.factor(polynomial.coeff_monomial(U**2))
    c01 = s.factor(polynomial.coeff_monomial(V))
    return c20, c01


def check_first_carry():
    c20, c01 = build_diagonal_weight_two()
    q = s.symbols("q")
    positive_cubic = (
        alpha**2*(alpha+1)**2*q**3
        + 2*(2*alpha+1)*((alpha-1)**2+2)*q**2
        + 6*(-alpha**2+4*alpha+1)*q
        + 16*alpha
    )
    expected_sum = -alpha**2*b*positive_cubic.subs(q, b-1)
    assert s.factor(c20+c01-expected_sum) == 0

    B = 2*(2*alpha+1)*((alpha-1)**2+2)
    C = 6*(-alpha**2+4*alpha+1)
    D = 16*alpha
    discriminant = s.factor(C**2-4*B*D)
    expected_discriminant = (-4*(5*alpha**2-4*alpha+3)
                             *(11*alpha**2+4*alpha-3))
    assert s.factor(discriminant-expected_discriminant) == 0

    # Termwise same-signness is false in the actual Hermite packet.
    aa = s.Rational(3, 2)
    assert c20.subs({alpha: aa, b: 2}) < 0
    assert c01.subs({alpha: aa, b: 2}) < 0
    assert c20.subs({alpha: aa, b: 3}) < 0
    assert c01.subs({alpha: aa, b: 3}) > 0
    assert expected_sum.subs({alpha: aa, b: 2}) < 0
    assert expected_sum.subs({alpha: aa, b: 3}) < 0


if __name__ == "__main__":
    check_first_carry()
    print("PASS: the actual row-1 U^2 and row-2 V carry is factored exactly")
    print("SIGN: individual allocations can oppose, so termwise total positivity fails")
    print("SURVIVAL: their grouped coefficient is strictly negative for alpha>0,b>1")
    print("NEXT: seek a grouped rank-one-boundary positivity recurrence")
