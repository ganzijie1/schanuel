#!/usr/bin/env python3
"""Exact checks for Note 1906's integral projector reduction."""

import sympy as sp


z, w = sp.symbols("z w")


def trunc(poly, variable, degree):
    return sp.series(poly, variable, 0, degree).removeO().expand()


def data(D, k):
    B = (1 - z) * (1 - 2 * z)
    inverse = sp.series(B ** (-D), z, 0, k).removeO().expand()
    G = []
    for ell in range(k):
        G.append(sp.expand(
            z**ell * B**D * trunc(B ** (-D), z, k - ell)
        ))
    return B, inverse, G


def apply_projector(poly, D, k):
    B = (1 - z) * (1 - 2 * z)
    inside = trunc(sp.expand(B ** (-D) * poly), z, k)
    return sp.expand(B**D * inside)


def original_cardinal(D, k, ell):
    y = sp.symbols("y")
    A = (1 - y) * (1 - y / sp.Integer(2))
    local = sp.expand(
        y**ell * A**D
        * sp.series(A ** (-D), y, 0, k - ell).removeO()
    )
    return local


def main():
    for D in range(1, 6):
        for k in range(1, D + 1):
            _, _, G = data(D, k)
            for ell, polynomial in enumerate(G):
                # Integral rescaling (1.2).
                H = original_cardinal(D, k, ell)
                assert sp.expand(H.subs(
                    {next(iter(H.free_symbols)): 2 * z}
                ) - 2**ell * polynomial) == 0

                # C(z^ell)=G_ell and its first k coefficients are cardinal.
                assert apply_projector(z**ell, D, k) == polynomial
                low = trunc(polynomial, z, k)
                assert low == z**ell

                # Idempotence on the cardinal image.
                assert apply_projector(polynomial, D, k) == polynomial

                # Translation formula (3.1) at all three relevant nodes.
                for s in (2, 3, 4):
                    left = sp.expand(H.subs(
                        {next(iter(H.free_symbols)): 2 - s + w}
                    ))
                    translated = sp.expand(
                        polynomial.subs(z, sp.Rational(2 - s, 2) + w)
                    )
                    for j in range(min(D + k, sp.degree(left, w) + 1)):
                        assert left.coeff(w, j) == (
                            sp.Integer(2) ** (ell - j)
                            * translated.coeff(w, j)
                        )

    # Integral translations preserve Z[z], while the half-translation does not.
    assert sp.Poly((z**2).subs(z, z - 1), z).domain == sp.ZZ
    assert sp.Poly((z**2).subs(z, z - sp.Rational(1, 2)), z).domain == sp.QQ
    assert sp.expand((z**2).subs(z, z - sp.Rational(1, 2))).coeff(z, 1) == -1
    assert sp.expand((z**3).subs(z, z - sp.Rational(1, 2))).coeff(z, 2) == -sp.Rational(3, 2)
    print("PASS: Note 1906 integral projector and unique half-translation")


if __name__ == "__main__":
    main()
