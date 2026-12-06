"""Asymptotic height ledger for the cofactor-etale grid descent."""
import sympy as sp


L = sp.symbols("L", positive=True)
kappa, A, B, C = sp.symbols("kappa A B C", positive=True)
logQ = kappa * sp.log(L)
bound = A * L * sp.log(L) + B * L * (C * logQ + 1)
ratio = sp.simplify(bound / (L * sp.log(L)))
assert sp.limit(ratio, L, sp.oo) == A + B * C * kappa

C_T = sp.symbols("C_T", positive=True)
assert sp.simplify(
    sp.limit(bound / (C_T * L * sp.log(L)), L, sp.oo)
    - (A + B * C * kappa) / C_T
) == 0

print("cofactor-grid specialization height is O(L log L): passed")
