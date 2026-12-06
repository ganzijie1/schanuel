#!/usr/bin/env python3
"""Exact low-dimensional elimination models for the anchored-jet norm gap."""

from __future__ import annotations

import sympy as sp


t, u, r = sp.symbols("t u r")

# A finite degree-two complete-intersection cover of the normalization line.
cover = u ** 2 - (t + 1)
jet = u + t
norm = sp.factor(sp.resultant(cover, jet, u))
trace = sp.rem(2 * jet, cover, u).coeff(u, 0)  # sum over the two roots is 2t
assert norm == t ** 2 - t - 1
assert trace == 2 * t
assert norm.free_symbols == {t}

# The graph of the nonconstant jet has dominant projection to the r-line;
# Groebner elimination therefore produces no nonzero polynomial in r alone.
graph_basis = sp.groebner([cover, r - jet], u, t, r, order="lex")
r_only = [polynomial.as_expr() for polynomial in graph_basis.polys
          if polynomial.as_expr().free_symbols <= {r}]
assert r_only == []

# A one-dimensional anchored model: V is b=a^2 and the selected point obeys
# exp(a)=a^2.  Algebraic elimination knows only V and leaves a free.
a, b, value = sp.symbols("a b value")
model_basis = sp.groebner([b - a ** 2, value - (a + b)], b, a, value, order="lex")
value_only = [polynomial.as_expr() for polynomial in model_basis.polys
              if polynomial.as_expr().free_symbols <= {value}]
assert value_only == []
assert sp.resultant(b - a ** 2, value - (a + b), b) == value - a ** 2 - a

# Algebraic specialization manufactures a scalar resultant, but it depends
# on an extra polynomial not satisfied by the transcendental anchored point.
specialization = sp.resultant(t ** 2 - 2, norm, t)
assert specialization == -1

print("PASS: finite-cover trace and norm remain nonconstant normalization functions")
print("PASS: eliminating every generic parameter gives no polynomial for a nonconstant jet value")
print("PASS: a scalar resultant appears only after an additional algebraic specialization")
