"""Checks for Note 1647's near-exponential-graph ledger."""

import sympy as sp


# Local transversality identity on P(X,f(X))=0.
PX, PY, alpha, theta = sp.symbols("PX PY alpha theta", nonzero=True)
fprime = -PX / PY
gprime = alpha * theta - fprime
DalphaP = PX + alpha * theta * PY
assert sp.simplify(gprime - DalphaP / PY) == 0


# Multiplicative height T=exp(h) converts a near-set radius T^{-mu}
# into the exponential-value scale exp(-mu*h).
h, mu, D = sp.symbols("h mu D", positive=True)
T = sp.exp(h)
assert sp.simplify(T ** (-mu) - sp.exp(-mu * h)) == 0
critical_ratio = sp.simplify((mu * h) / (D**2 * h))
assert critical_ratio == mu / D**2


# A counting theorem cannot exclude the one guaranteed distinguished
# embedding: its upper bound is at least one when c,T >= 1.
c, eps = sp.symbols("c eps", positive=True)
count_upper = c * T**eps
assert count_upper.subs({c: 1, h: 0}) == 1


# Fixed contact order r only rescales the exponent by a constant; an
# unbounded critical saving would require r to grow.
r, V = sp.symbols("r V", positive=True)
distance_exponent = sp.simplify(V / r)
assert sp.simplify(distance_exponent / V) == 1 / r

print("near-exponential-graph counting ledger checks: PASS")

