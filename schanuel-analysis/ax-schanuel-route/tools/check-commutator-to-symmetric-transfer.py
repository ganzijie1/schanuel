#!/usr/bin/env python3
"""Exact lattice audit for commutator-to-symmetric transfers (Note 1497)."""

from fractions import Fraction
from math import gcd

import sympy as sp
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def smith(M):
    S = smith_normal_form(M, domain=ZZ)
    return [abs(int(S[i, i])) for i in range(min(S.rows, S.cols))
            if S[i, i]]


# Ordered tensor basis: ff, fh, hf, hh.
# Columns ff, fh+hf, hh, fh-hf in the ordered basis.
sym_alt_columns = Matrix([[1, 0, 0, 0],
                          [0, 1, 0, 1],
                          [0, 1, 0, -1],
                          [0, 0, 1, 0]])
assert abs(int(sym_alt_columns.det())) == 2
assert smith(sym_alt_columns) == [1, 1, 1, 2]

alt = Matrix([[0, 1, -1, 0]])
anti_inclusion = Matrix([0, 1, -1, 0])
assert (alt * anti_inclusion)[0] == 2

# Diagonal multiplication kills the antisymmetric sector.
diagonal = Matrix([[1, 0, 0, 0],
                   [0, 1, 1, 0],
                   [0, 0, 0, 1]])
assert diagonal * anti_inclusion == Matrix.zeros(3, 1)

print('M target-content transfer-index rational-denominator '
      'alt-Fitting diagonal-target')
for M in list(range(2, 33)) + [120, 240, 264, 691, 1000]:
    target = Matrix([2, -M, -M, 0])
    commutator = M * anti_inclusion
    content = gcd(2, M)
    transfer_index = M // content

    # Z*Q intersect M*S = transfer_index * Z*Q.  Coordinate divisibility
    # proves both inclusion and minimality.
    assert all((transfer_index * int(x)) % M == 0 for x in target)
    for n in range(1, transfer_index):
        assert any((n * int(x)) % M for x in target)

    # Any rational map det(L)->Sym^2(L) sending M*omega to Q has vector
    # Q/M; its least common denominator is exactly M/gcd(M,2).
    rational_image = [Fraction(int(x), M) for x in target]
    denominator = 1
    for x in rational_image:
        denominator = sp.ilcm(denominator, x.denominator)
    assert denominator == transfer_index

    # The commutator line has Fitting index M; tensor alternation adds only
    # the fixed polarization factor two.
    assert smith(Matrix([[M]])) == [M]
    assert alt * commutator == Matrix([2*M])
    diagonal_target = diagonal * target
    assert diagonal_target == Matrix([2, -2*M, 0])
    print(M, content, transfer_index, denominator, M,
          tuple(map(int, diagonal_target)))

# Two-variable diagonal and first normal jet.
x, y, M = sp.symbols('x y M')
f = 1 + 2*x + 3*x**2 + 5*x**3
h = 2 - x + 4*x**2 + 7*x**3
fy = f.subs(x, y)
hy = h.subs(x, y)
g = f + M*h
gy = fy + M*hy
K = sp.expand(f*gy - g*fy)
base = sp.expand(f*hy - h*fy)
assert sp.expand(K - M*base) == 0
assert sp.expand(K.subs(y, x)) == 0
normal = sp.expand(sp.diff(K, y).subs(y, x))
wronskian = sp.expand(f*sp.diff(h, x) - h*sp.diff(f, x))
assert sp.expand(normal - M*wronskian) == 0

# The Poisson/intersection bracket has the same unavoidable M.  Use a
# genuine two-variable test pair.
u, v = sp.symbols('u v')
F = 1 + u + 2*v + u*v + u**2
H = 2 - u + v + 3*u*v + v**2
G = F + M*H
bracket = sp.diff(F, u)*sp.diff(G, v) - sp.diff(F, v)*sp.diff(G, u)
bracket_FH = sp.diff(F, u)*sp.diff(H, v) - sp.diff(F, v)*sp.diff(H, u)
assert sp.expand(bracket - M*bracket_FH) == 0

print('commutator-to-symmetric transfer audit: passed')
