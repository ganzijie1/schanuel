#!/usr/bin/env python3
"""Smith invariants of one- and two-dimensional deck evaluation grids."""

from math import factorial

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


for degree in range(1, 9):
    vandermonde = sp.Matrix([[point**power for power in range(degree+1)]
                             for point in range(degree+1)])
    smith = smith_normal_form(vandermonde, domain=ZZ)
    diagonal = [abs(int(smith[i, i])) for i in range(degree+1)]
    assert diagonal == [factorial(index) for index in range(degree+1)]

for degree in range(1, 6):
    vandermonde = sp.Matrix([[point**power for power in range(degree+1)]
                             for point in range(degree+1)])
    grid = sp.kronecker_product(vandermonde, vandermonde)
    smith = smith_normal_form(grid, domain=ZZ)
    diagonal = [abs(int(smith[i, i])) for i in range(grid.rows)]
    assert diagonal[-1] == factorial(degree)**2
    assert abs(int(grid.det())) == (
        sp.prod(factorial(index) for index in range(degree+1))
        ** (2*(degree+1))
    )

print("note2338 deck-grid Smith factorials verified")

