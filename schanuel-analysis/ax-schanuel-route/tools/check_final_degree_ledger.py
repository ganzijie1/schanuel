"""Separated-scale final degree ledger under the explicit line-morphism target."""
import sympy as sp


L = sp.symbols("L", positive=True)
qlog, A, theta = sp.symbols("qlog A theta", positive=True)
T = L * sp.log(L) ** 2
smallness = (2 - theta) * L * sp.log(L)
transition = A * L * sp.log(L)
margin = T * qlog / 6 - transition + smallness

assert sp.limit(margin / T, L, sp.oo) == qlog / 6
assert sp.limit((transition + smallness) / T, L, sp.oo) == 0

print("final separated-scale degree ledger: passed")
