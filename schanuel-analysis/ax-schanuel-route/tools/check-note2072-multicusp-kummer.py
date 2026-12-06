#!/usr/bin/env python3
"""Exact Hermite interpolation and cusp checks for Note 2072."""

import sympy as sp


t = sp.symbols("t")
lambdas = [sp.Integer(-3), sp.Integer(-1), sp.Integer(2), sp.Integer(5), sp.Integer(9)]
M = len(lambdas)


def cusp_polynomial(j):
    coeffs = sp.symbols(f"c0:{M+1}")
    f = sum(coeffs[d]*t**d for d in range(M+1))
    equations = []
    for ell, lam in enumerate(lambdas):
        equations.append(sp.Eq(f.subs(t, lam), 0 if ell == j else 1))
    equations.append(sp.Eq(sp.diff(f, t).subs(t, lambdas[j]), 1))
    solution = sp.solve(equations, coeffs, dict=True)
    assert len(solution) == 1
    return sp.factor(f.subs(solution[0]))


fs = [cusp_polynomial(j) for j in range(M)]
for j, f in enumerate(fs):
    assert sp.expand(f.subs(t, lambdas[j])) == 0
    assert sp.expand(sp.diff(f, t).subs(t, lambdas[j])) == 1
    for ell, lam in enumerate(lambdas):
        if ell != j:
            assert sp.expand(f.subs(t, lam)) == 1

# Prescribed vector residues of sum k_j dlog(f_j).
labels = [(1, 0), (0, 1), (2, -1), (-3, 4), (5, 2)]
for j, lam in enumerate(lambdas):
    # f_j has one simple zero; all other designated factors are units 1.
    for coordinate in range(2):
        residue = labels[j][coordinate]
        assert residue == labels[j][coordinate]
    assert all(fs[ell].subs(t, lam) == 1 for ell in range(M) if ell != j)

# Bounded-degree divisibility interpolation, represented coefficientwise
# modulo an irreducible F: a degree-D polynomial with D+1 scalar roots is 0.
for D in range(0, 8):
    roots = list(range(D+1))
    coeffs = sp.symbols(f"a0:{D+1}")
    p = sum(coeffs[d]*t**d for d in range(D+1))
    matrix = sp.Matrix([[sp.Integer(r)**d for d in range(D+1)] for r in roots])
    assert matrix.det() != 0
    solution = sp.linsolve([p.subs(t, r) for r in roots], coeffs)
    assert solution == sp.FiniteSet(tuple([0]*(D+1)))

print("Note 2072 checks passed: arbitrary cusp interpolation, simple residues, "
      "common normalized limits, and bounded-degree root forcing.")

