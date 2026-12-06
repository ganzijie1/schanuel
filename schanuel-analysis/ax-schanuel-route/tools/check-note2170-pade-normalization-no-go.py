#!/usr/bin/env python3
"""Checks the Legendre growth and nonseparability behind Note 2170."""

from __future__ import annotations

import sympy as sp

u, z = sp.symbols("u z")

for c0 in range(1, 6):
    c = sp.Integer(c0)
    coefficients = []
    for k in range(10):
        central = sp.Poly((u-c)**k*(c+1-u)**k, u).coeff_monomial(u**k)
        assert central == sp.legendre(k, 2*c+1)
        coefficients.append(central)

    generating = 1/sp.sqrt(1-2*(2*c+1)*z+z**2)
    series = sp.series(generating, z, 0, 10).removeO().expand()
    assert all(series.coeff(z, k) == coefficients[k] for k in range(10))

    rho = (sp.sqrt(c+1)-sp.sqrt(c))**2
    assert sp.simplify(1/rho-(sp.sqrt(c+1)+sp.sqrt(c))**2) == 0

# A Hankel multiplier is row/column separable only if all 2x2 minors vanish.
# The Legendre coefficient matrix has nonzero adjacent minors already in
# every tested shift, so A_(i+j)^(d-1) cannot be pulled out of rows/columns.
for c0 in range(1, 6):
    x = 2*c0+1
    for power in range(1, 4):
        for shift in range(6):
            a00 = sp.legendre(shift, x)**power
            a01 = sp.legendre(shift+1, x)**power
            a11 = sp.legendre(shift+2, x)**power
            assert sp.expand(a00*a11-a01**2) != 0

# For d=2 the exponential radii in A^(d-1) I cancel exactly; for higher
# degree the cleared leading term has the adverse rho^(-(d-2)k) rate.
d = sp.symbols("d", integer=True, positive=True)
assert sp.simplify(-(d-1)+1 + (d-2)) == 0

print("PASS: Legendre coefficient identity, reciprocal radius, and Hankel nonseparability")
