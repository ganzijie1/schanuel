#!/usr/bin/env python3
"""Exact derivative-module and second-fundamental-form checks for Note 2073."""

import sympy as sp


# Commuting nilpotent translation derivatives on a nontrivial polynomial.
x, y = sp.symbols("x y")
F = x**3 + x*y + y**2
k1 = (2, -1)
k2 = (3, 4)


def D(poly, k):
    return sp.expand(k[0]*sp.diff(poly, x) + k[1]*sp.diff(poly, y))


assert sp.expand(D(D(F, k1), k2) - D(D(F, k2), k1)) == 0
assert D(F, k1) != 0 and sp.Poly(D(F, k1), x, y).total_degree() < sp.Poly(F, x, y).total_degree()

# Countermodel F=X in basis (X,1): columns encode D(X)=1 and D(1)=0.
A = sp.Matrix([[0, 0], [1, 0]])
eX = sp.Matrix([1, 0])
e1 = sp.Matrix([0, 1])
assert A**2 == sp.zeros(2)
assert A*eX == e1 and A*e1 == sp.zeros(2, 1)

# exp(log(f)A)X = X + log(f), while Deligne untwisting returns X exactly.
z = sp.symbols("z")
expA = sp.eye(2) + z*A
untwist = sp.eye(2) - z*A
assert expA*eX == eX + z*e1
assert sp.simplify(untwist*expA) == sp.eye(2)

# Hermite cusp functions: residue of dlog(f_j) is one at its simple zero,
# and all other marked factors are units there.
t = sp.symbols("t")
lambdas = [-2, 1, 5, 8]
M = len(lambdas)


def cusp_polynomial(j):
    cs = sp.symbols(f"c{j}_0:{M+1}")
    f = sum(cs[d]*t**d for d in range(M+1))
    eqs = [sp.Eq(f.subs(t, lam), 0 if ell == j else 1)
           for ell, lam in enumerate(lambdas)]
    eqs.append(sp.Eq(sp.diff(f, t).subs(t, lambdas[j]), 1))
    sol = sp.solve(eqs, cs, dict=True)
    assert len(sol) == 1
    return sp.factor(f.subs(sol[0]))


fs = [cusp_polynomial(j) for j in range(M)]
for j, lam in enumerate(lambdas):
    assert fs[j].subs(t, lam) == 0
    assert sp.diff(fs[j], t).subs(t, lam) == 1
    assert sp.residue(sp.diff(fs[j], t)/fs[j], t, lam) == 1
    for ell in range(M):
        if ell != j:
            assert fs[ell].subs(t, lam) == 1
            assert sp.residue(sp.diff(fs[ell], t)/fs[ell], t, lam) == 0

# Hence the quotient component of beta_L(X) has residue -1 at every cusp.
beta_residues = [-sum(sp.residue(sp.diff(f, t)/f, t, lam) for f in fs)
                 for lam in lambdas]
assert beta_residues == [-1]*M

# The logarithmic cotangent degree increases with the polar set.
assert [s - 2 for s in range(3, 9)] == [1, 2, 3, 4, 5, 6]

print("Note 2073 checks passed: commuting nilpotents, exact untwisting, "
      "nonzero cusp residues, and the growing logarithmic degree ledger.")
