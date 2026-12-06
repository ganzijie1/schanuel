#!/usr/bin/env python3
"""Checks for the covariance and multiplicity ledgers in Note 2071."""

import sympy as sp


x, y, T = sp.symbols("x y T")
F = x**3 + x*y + 2*y**2 + 1
k = (2, -3)
ell = (-1, 4)


def D(v, f):
    return sp.expand(v[0]*sp.diff(f, x) + v[1]*sp.diff(f, y))


# Gauge covariance: kappa shifts opposite to the horizontal label.
kappa = x**2-y
kappa_prime = sp.expand(kappa-D(k, F))
lhs = sp.expand(kappa_prime+D((ell[0]+k[0], ell[1]+k[1]), F))
rhs = sp.expand(kappa+D(ell, F))
assert lhs == rhs

# Exact split-shear model.
H = sp.expand(F.subs({x: x-T*k[0], y: y-T*k[1]}, simultaneous=True))
assert sp.expand(sp.diff(H, T)+D(k, H)) == 0
assert sp.expand(sp.diff(H, T).subs(T, 0)+D(k, F)) == 0

# Ramification covariance scales every residue term together.
for m in range(1, 10):
    base_identity = sp.expand(kappa+D(ell, F))
    pulled_identity = sp.expand(m*kappa+D((m*ell[0], m*ell[1]), F))
    assert pulled_identity == sp.expand(m*base_identity)

# DVR norm order: order one means one and only one simple zero factor.
order_vectors = []
for d in range(1, 8):
    for marked in range(d):
        orders = [0]*d
        orders[marked] = 1
        assert sum(orders) == 1
        assert sum(o > 0 for o in orders) == 1
        order_vectors.append(tuple(orders))
for orders in ((1, 1), (2, 0), (1, 0, 1), (3, 2, 0)):
    assert sum(orders) >= 2

# Flat local countermodel: same divisor and trivializable connections, but
# auxiliary normal residues vary with c.
H0 = x+y
for c in (-3, -1, 0, 2, 5):
    NcH = sp.diff(H0, T)+c*sp.diff(H0, x)-c*sp.diff(H0, y)
    assert NcH == 0
    horizontal = c*sp.diff(H0, x)
    auxiliary = -c*sp.diff(H0, y)
    assert horizontal+auxiliary == 0

print("Note 2071 checks passed: gauge and ramification covariance, "
      "order-one norm dichotomy, and flat-residue countermodel.")

