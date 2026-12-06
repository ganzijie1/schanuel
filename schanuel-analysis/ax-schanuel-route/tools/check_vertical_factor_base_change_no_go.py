"""A vertical scalar factor cannot increase horizontal multiplicity over Q/C."""
import sympy as sp


mu = sp.symbols("mu")
p = 7
for b in range(1, 8):
    vertical_times_horizontal = sp.Poly(p**b * mu, mu, domain=sp.QQ).monic()
    horizontal = sp.Poly(mu, mu, domain=sp.QQ)
    assert vertical_times_horizontal == horizontal

    # A purely vertical cyclic factor becomes the unit ideal.
    vertical = sp.groebner([p**b], mu, domain=sp.QQ)
    assert vertical.polys[0].as_expr() == 1

print("vertical Fitting factors cannot raise complex horizontal multiplicity: passed")
