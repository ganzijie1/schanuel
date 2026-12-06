"""A polynomial grid denominator reintroduces an n^2 log n evaluation cost."""
import sympy as sp


n, kappa = sp.symbols("n kappa", positive=True)
degree = n**2 / 2
logQ = kappa * sp.log(n)
grid_cost = degree * logQ
airy = n**2
assert sp.limit(airy / grid_cost, n, sp.oo) == 0

print("growing-grid evaluation overwhelms the O(n^2) Airy window: passed")
