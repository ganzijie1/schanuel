#!/usr/bin/env python3
"""Checks for Note 2216's logarithmic-monodromy exit."""

import sympy as sp


z = sp.symbols("z")
betas = [sp.Rational(2), sp.Rational(3), sp.Rational(5), sp.Rational(7)]
poles = [-1/(beta - 1) for beta in betas]
assert len(set(poles)) == len(poles)


# Independent simple-pole residues: a rational derivative has residue zero,
# so no nontrivial constant combination of these logarithmic derivatives is
# rationally exact.
u = sp.symbols(f"u0:{len(betas)}")
one_form = sum(u[i]*(betas[i] - 1)/(1 + (betas[i] - 1)*z)
               for i in range(len(betas)))
for i, pole in enumerate(poles):
    residue = sp.simplify(sp.limit((z - pole)*one_form, z, pole))
    assert residue == u[i]


# A polynomial invariant under independent additive translations is constant.
X = sp.symbols("X0:4")
degree = 4
monomials = []
for exponents in __import__("itertools").product(range(degree + 1), repeat=4):
    if sum(exponents) <= degree:
        monomials.append(sp.prod(X[i]**exponents[i] for i in range(4)))
coefficients = sp.symbols(f"c0:{len(monomials)}")
P = sum(coefficients[i]*monomials[i] for i in range(len(monomials)))
equations = []
for i in range(4):
    shifted = sp.expand(P.subs(X[i], X[i] + 1) - P)
    equations.extend(sp.Poly(shifted, *X).coeffs())
solution = sp.linsolve(equations, coefficients)
vector = next(iter(solution))
for coefficient, expression in zip(coefficients, vector):
    monomial = monomials[coefficients.index(coefficient)]
    if monomial != 1:
        assert expression == 0

print("note2216 distinct residues and additive monodromy invariants verified")

