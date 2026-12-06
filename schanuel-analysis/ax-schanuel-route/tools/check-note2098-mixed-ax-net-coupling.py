#!/usr/bin/env python3
"""Symbolic audit of the mixed Ax--Schanuel coupling ledger."""

import sympy as sp


A1, A2 = sp.symbols("A1 A2", integer=True, nonnegative=True)
z1, z2 = sp.symbols("z1 z2", integer=True, nonnegative=True)
d1, d2 = sp.symbols("d1 d2", integer=True, nonnegative=True)
a, r, w = sp.symbols("a r w", integer=True, nonnegative=True)

delta1 = A1 - z1 - d1
delta2 = A2 - z2 - d2
coupled = (A1 + A2 - a) - (z1 + z2 - r) - (d1 + d2 - w)
assert sp.expand(coupled - (delta1 + delta2 - a + r + w)) == 0

# Independent product: dimensions simply add.
assert sp.expand(coupled.subs({a: 0, r: 0, w: 0}) - delta1 - delta2) == 0

# Marked-point slice of factor 2: the entire auxiliary contribution cancels.
slice_value = coupled.subs({a: A2, r: z2, w: d2})
assert sp.expand(slice_value - delta1) == 0

# An algebraic graph removes equal algebraic and analytic dimensions.
t = sp.symbols("t", integer=True, nonnegative=True)
graph_value = coupled.subs({a: t, r: t, w: 0})
assert sp.expand(graph_value - delta1 - delta2) == 0

# One uncharged equation over equality factors gives slack -1.
winning = coupled.subs({A1: z1 + d1, A2: z2 + d2,
                         a: 1, r: 0, w: 0})
assert sp.expand(winning + 1) == 0

# Losing one weak-special direction consumes the one algebraic equation.
weak_loss = coupled.subs({A1: z1 + d1, A2: z2 + d2,
                           a: 1, r: 0, w: 1})
assert sp.expand(weak_loss) == 0

print("PASS: Note 2098 mixed Ax--Schanuel net-coupling ledger")
print("  product slack is additive")
print("  marked slices and algebraic graph couplings have zero net gain")
print("  one equation contradicts Ax--Schanuel only when r=w=0 and slack=0")
