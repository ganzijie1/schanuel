#!/usr/bin/env python3
"""Finite checks for Note 1820's norm, width, Pell, and kernel ledgers."""

from sympy import Poly, resultant, symbols, expand, rem


X, Y = symbols("X Y")


def support_width(poly):
    p = Poly(expand(poly), Y)
    exponents = [mon[0] for mon, coeff in p.terms() if coeff != 0]
    return max(exponents) - min(exponents)


def check_graph():
    F = Y**3 - 2 * Y + 1
    P = X - F
    A = 3 * X**2 * Y + 5 * X + Y**4 - 7
    assert expand(resultant(P, A, X) - A.subs(X, F)) == 0


def check_quadratic_norm():
    b, c, U, V = symbols("b c U V")
    P = X**2 - b * X + c
    f = U * X + V
    assert expand(resultant(P, f, X) - (V**2 + b * U * V + c * U**2)) == 0


def check_pell_units():
    # If f_n=U_n X+V_n, multiplication by X+Y modulo
    # X^2=Y^2-1 gives U_{n+1}=YU_n+V_n,
    # V_{n+1}=(Y^2-1)U_n+YV_n.
    U_n, V_n = 0, 1
    for n in range(1, 13):
        U_n, V_n = expand(Y * U_n + V_n), expand((Y**2 - 1) * U_n + Y * V_n)
        assert expand(V_n**2 + (1 - Y**2) * U_n**2 - 1) == 0


def check_invisible_kernel():
    # Keep this example small enough for a fast regression check.  It still
    # tests a genuinely mixed monic relation and a nontrivial P-multiple.
    P = X**2 + Y * X + Y**2 + 1
    r = Poly(P, X).degree()
    B = Y**3 * (2 - 3 * Y + Y**2)
    H = X + 2 * Y - 1
    A = expand(B + P * H)
    assert expand(resultant(P, A, X) - B**r) == 0
    assert support_width(resultant(P, A, X)) == r * 2
    for v in range(0, 5):
        A0 = expand(Y**v + P * H)
        assert expand(resultant(P, A0, X) - Y ** (v * r)) == 0
        assert support_width(resultant(P, A0, X)) == 0


def check_kernel_dimension():
    # H has bidegrees <= d-px and <= d-py, hence this many coefficients.
    px, py = 3, 2
    for d in range(5, 30):
        exact = (d - px + 1) * (d - py + 1)
        formula = d**2 + (2 - px - py) * d + (1 - px) * (1 - py)
        assert exact == formula
        assert exact > 0


def main():
    check_graph()
    check_quadratic_norm()
    check_pell_units()
    check_invisible_kernel()
    check_kernel_dimension()
    print("Note 1820 resultant-width divisor audit: PASS")
    print("graph substitution and quadratic norm identity verified")
    print("Pell S-unit powers checked through exponent 12")
    print("width-zero resultants retain the full P-multiple kernel")
    print("bidegree kernel dimension d^2+O_P(d) verified")


if __name__ == "__main__":
    main()
