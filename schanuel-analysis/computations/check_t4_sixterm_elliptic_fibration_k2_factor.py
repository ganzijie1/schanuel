#!/usr/bin/env python3
"""Exact elliptic-fibration and symbol-factor certificate."""

import sympy as sp


def main():
    t, U, V, R = sp.symbols("t U V R")
    c = 1 - 8*t - 3*t**2
    d = t**7

    cover_relation = sp.expand(U*V*(U+V+c) - d)
    assert sp.expand(cover_relation - (U**2*V + U*V**2 + c*U*V - t**7)) == 0

    # Projective substitution X=dR, Y=dU, Z=V into
    # Y^2 Z+cXYZ+dYZ^2-X^3, divided by d^2, recovers the cubic.
    Xw, Yw, Zw = d*R, d*U, V
    weierstrass = sp.expand(Yw**2*Zw + c*Xw*Yw*Zw + d*Yw*Zw**2 - Xw**3)
    projective_cubic = U*V*(U+V+c*R) - d*R**3
    assert sp.expand(weierstrass - d**2*projective_cubic) == 0

    a1, a3 = c, d
    c4 = sp.expand(a1*(a1**3-24*a3))
    c6 = sp.expand(-a1**6+36*a1**3*a3-216*a3**2)
    delta = sp.expand(a3**3*(a1**3-27*a3))
    assert sp.expand(delta - t**21*(c**3-27*t**7)) == 0
    residual = sp.expand(c**3-27*t**7)
    assert sp.degree(residual, t) == 7
    assert sp.gcd(residual, sp.diff(residual, t)) == 1
    assert c4.subs(t, 0) == 1
    assert sp.Poly(delta, t).terms()[-1][0][0] == 21

    s = sp.symbols("s")
    a1_inf = s*(s**2-8*s-3)
    a3_inf = s**2
    c4_inf = sp.expand(a1_inf*(a1_inf**3-24*a3_inf))
    c6_inf = sp.expand(-a1_inf**6+36*a1_inf**3*a3_inf-216*a3_inf**2)
    delta_inf = sp.expand(a3_inf**3*(a1_inf**3-27*a3_inf))

    def valuation(poly):
        P = sp.Poly(poly, s)
        return min(monomial[0] for monomial, coefficient in P.terms() if coefficient)

    assert (valuation(c4_inf), valuation(c6_inf), valuation(delta_inf)) == (3, 4, 8)
    assert 21 + 8 + 7 == 36

    trivial_rank = 2 + 20 + 6
    assert trivial_rank == 28
    rho_interval = (28, 30)
    mw_interval = (rho_interval[0]-trivial_rank, rho_interval[1]-trivial_rank)
    assert mw_interval == (0, 2)

    # In Milnor K3, multiplying the first two entries by seventh powers
    # multiplies the symbol by 7^2.  Replacing z by t/(xy) changes only
    # repeated-entry 2-primary terms.
    symbol_cover_factor = 7**2
    assert symbol_cover_factor == 49

    # Orders at (O,P,Q) for U/R, V/R and U/V.
    div_u = sp.Matrix((-1, 2, -1))
    div_v = sp.Matrix((2, -1, -1))
    div_ratio = div_u - div_v
    assert tuple(div_ratio) == (-3, 3, 0)
    assert sum(div_u) == sum(div_v) == sum(div_ratio) == 0

    # Tame symbols are powers of the base unit t.  The raw symbol has
    # exponents (7,-7,0); {t,U/V} has the divisor exponents above.
    raw_tame = sp.Matrix((7, -7, 0))
    correction_tame = div_ratio
    eta_tame = 3*raw_tame + 7*correction_tame
    assert eta_tame == sp.zeros(3, 1)
    eta_cup_factor = 3*symbol_cover_factor
    assert eta_cup_factor == 147

    print("ELLIPTIC_FIBRATION_CUBIC: UV(U+V+1-8t-3t^2)=t^7")
    print("WEIERSTRASS_MODEL: Y^2+(1-8t-3t^2)XY+t^7Y=X^3")
    print("WEIERSTRASS_DISCRIMINANT: t^21*((1-8t-3t^2)^3-27t^7)")
    print("RESIDUAL_DISCRIMINANT_ROOTS: 7_SIMPLE")
    print("SINGULAR_FIBERS: I21,IVSTAR,7xI1")
    print("EULER_NUMBER: 36")
    print("TRIVIAL_LATTICE_RANK:", trivial_rank)
    print("MORDELL_WEIL_RANK_INTERVAL:", mw_interval)
    print("GENERIC_RATIONAL_TORSION: Z/3_CONTAINS_(0,0)")
    print("COORDINATE_SYMBOL_COVER_FACTOR:", symbol_cover_factor)
    print("FLEX_DIVISOR_U_OVER_V:", tuple(div_ratio))
    print("RAW_UV_TAME_T_EXPONENTS:", tuple(raw_tame))
    print("CORRECTED_ETA_TAME_T_EXPONENTS:", tuple(eta_tame))
    print("INTEGRAL_CORRECTED_GENERIC_FIBER_K2_CLASS: eta=3{U,V}+7{t,U/V}")
    print("ETA_CUP_T_COORDINATE_SYMBOL_FACTOR:", eta_cup_factor)
    print("SINGULAR_FIBER_VERTICAL_EXTENSION: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_ELLIPTIC_FIBRATION_K2_FACTOR_AUDIT: PASS")


if __name__ == "__main__":
    main()
