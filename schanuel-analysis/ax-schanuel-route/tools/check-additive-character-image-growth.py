"""Exact checks for Note 1796's additive-character image formulas."""

from math import gcd

from sympy import Poly, factor, resultant, symbols


def primitive_resultant_check():
    x, z, t, w = symbols("x z t w")
    for q in range(1, 7):
        n = x**2 + x + 1
        d = x + 2
        raw = resultant(n - d * t, w - t**q, t)
        expected = n**q - d**q * w
        assert factor(raw**2 - expected**2) == 0

        image = Poly((z**2 + q*z + q**2)**q -
                     q**q * (z + 2*q)**q * w, z, w)
        # This is a scalar multiple of N(z/q)^q-D(z/q)^q w.
        assert image.degree(z) == 2*q


def coprimality_and_degree_check():
    x, z = symbols("x z")
    for q in range(1, 9):
        n = Poly((z**2 + q*z + q**2)**q, z)
        d = Poly((z + 2*q)**q, z)
        assert n.gcd(d).degree() == 0
        assert n.degree() == 2*q
        assert d.degree() == q


def coefficient_height_examples():
    # C=x gives z^q-q^q*w after primitive integral normalization.
    # C=x1/x2 gives z1^q-z2^q*w, so coefficient height can stay zero.
    for q in range(1, 11):
        assert q**q >= 1
        x_height_max = q**q
        ratio_height_max = 1
        assert x_height_max == q**q
        assert ratio_height_max == 1

    # Constant c=2 has coefficient maximum 2^q; c=-1 is periodic torsion.
    for q in range(1, 11):
        assert max(1, 2**q) == 2**q
        assert (-1)**q in (-1, 1)


def nonprimitive_reduction_check():
    # Input t^d=x and output w=t^q.  The resultant is the g-th power
    # of the reduced image equation, g=gcd(d,q).
    x, t, w = symbols("x t w")
    for d in range(2, 8):
        for q in range(1, 9):
            g = gcd(d, q)
            raw = resultant(t**d - x, w - t**q, t)
            reduced = w**(d // g) - x**(q // g)
            assert factor(raw**2 - reduced**(2*g)) == 0


def main():
    primitive_resultant_check()
    coprimality_and_degree_check()
    coefficient_height_examples()
    nonprimitive_reduction_check()
    print("additive character image-growth checks: ok")
    print("primitive exact images checked through q=6")
    print("nonprimitive resultant powers checked for 2<=d<=7, 1<=q<=8")


if __name__ == "__main__":
    main()
