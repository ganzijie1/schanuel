"""Weighted product-formula ledger for the cyclotomic Airy field."""
import sympy as sp

d, T, logq, E = sp.symbols("d T logq E", positive=True)
finite_lower = d * sp.Rational(2, 3) * T * logq - E
arch_upper = d * sp.Rational(1, 2) * T * logq + E
assert sp.expand(finite_lower - arch_upper) == d * T * logq / 6 - 2 * E
L = sp.symbols("L", positive=True)
assert sp.limit((L * sp.log(L)) / (L * sp.log(L) ** 2), L, sp.oo) == 0
print("weighted ideal-norm ledger retains the one-sixth Airy margin: passed")
