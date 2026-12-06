"""Check the universal jet determinant of 1,L,...,L^n at a simple zero."""

import math

import sympy as sp


z, c = sp.symbols("z c")

for n in range(1, 6):
    higher = sp.symbols(f"a2:{n + 2}")
    L = c * z + sum(higher[r - 2] * z**r for r in range(2, n + 2))
    columns = [sp.expand(L**j) for j in range(n + 1)]
    matrix = sp.Matrix([
        [sp.diff(column, z, i).subs(z, 0) for column in columns]
        for i in range(n + 1)
    ])
    expected = sp.prod(math.factorial(j) * c**j for j in range(n + 1))
    assert sp.expand(matrix.det() - expected) == 0

print("power-jet determinants through n=5 are exactly the universal triangular factor")
