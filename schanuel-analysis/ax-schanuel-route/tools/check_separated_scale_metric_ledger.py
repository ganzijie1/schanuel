"""Separated-scale ledger: fixed-L transition cost is o(T)."""
import sympy as sp


L = sp.symbols("L", positive=True)
A = sp.symbols("A", positive=True)
T = L * sp.log(L) ** 2
cost = A * L * sp.log(L)

assert sp.limit(cost / T, L, sp.oo) == 0
assert sp.limit((T / 6 - cost) / T, L, sp.oo) == sp.Rational(1, 6)

print("separated scale makes fixed-L metric transition o(T): passed")
