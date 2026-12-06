#!/usr/bin/env python3
"""Exact toy checks for Note 1470."""

import math
import sympy as sp


u1, u2, s, w = sp.symbols("u1 u2 s w")


def restrict_to_V(expr):
    return sp.expand(expr.subs({u1: 0, u2: 0, s: 0}))


# Nonintegrable Heisenberg model.
def X1(f):
    return sp.diff(f, u1)


def X2(f):
    return sp.diff(f, u2) + u1 * sp.diff(f, s)


f = s
assert restrict_to_V(X1(f)) == 0
assert restrict_to_V(X2(f)) == 0
assert restrict_to_V(X1(X2(f)) - X2(X1(f))) == 1

# An arbitrary quadratic correction has symmetric Hessian contribution, so
# it cannot alter the alternating commutator value.
normal = (u1, u2, s)
coeffs = sp.symbols("q0:6")
quadratic_monomials = (u1**2, u1*u2, u1*s, u2**2, u2*s, s**2)
q = sum(c*m for c, m in zip(coeffs, quadratic_monomials))
assert sp.simplify(
    restrict_to_V(X1(X2(f + q)) - X2(X1(f + q))) - 1
) == 0

# Integrable curved-transversal model.  The quotient curve s=w^2 has
# nonzero second derivative, but its equation is an exact first integral.
F = s - w**2
assert sp.diff(F, u1) == 0
assert sp.diff(F, u2) == 0
assert sp.diff(F, w, 2) == -2

# Symbol ranks: for rank(E)=3 -> rank(D*)=2 with a one-dimensional kernel,
# Sym^T(E) -> Sym^T(D*) is onto and its kernel has the predicted dimension.
for T in range(1, 9):
    dim_sym_E = math.comb(T + 2, 2)
    dim_sym_D = T + 1
    dim_L_sym = math.comb(T + 1, 2)
    assert dim_sym_E - dim_sym_D == dim_L_sym

# One-variable exponential truncations realize every finite lift.  Along
# the leaf x=a+t, y=b exp(t), exp(t) E_m(-t)-1 starts in degree m+1.
t = sp.symbols("t")
for m in range(1, 9):
    Eminus = sum((-t)**k / sp.factorial(k) for k in range(m + 1))
    series = sp.series(sp.exp(t) * Eminus - 1, t, 0, m + 2).removeO()
    for degree in range(m + 1):
        assert sp.expand(series).coeff(t, degree) == 0
    assert sp.expand(series).coeff(t, m + 1) != 0

print("restricted differential powers / Spencer checks passed")
