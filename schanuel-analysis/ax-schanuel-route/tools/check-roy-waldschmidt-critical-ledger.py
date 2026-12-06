"""Check the asymptotic parameter identities in Note 1640."""

import sympy as sp

D, h, M, L, U = sp.symbols("D h M L U", positive=True)

U0 = D**2 * h * sp.sqrt(M / L)
S = sp.sqrt(D)
T0 = U0 / (D * M)
T = U0 / (D ** sp.Rational(3, 2) * h)
S0 = U0 / (D * L)

assert sp.simplify(T0 - D * h / sp.sqrt(M * L)) == 0
assert sp.simplify(T - sp.sqrt(D * M / L)) == 0
assert sp.simplify(S0 - D * h * sp.sqrt(M) / L ** sp.Rational(3, 2)) == 0

critical_left = sp.simplify(S0 * S**2)
critical_right = sp.simplify(T0 * T**2)
assert sp.simplify(critical_left / critical_right) == 1

secondary_ratio = sp.simplify((S0 * S) / T**2)
assert sp.simplify(secondary_ratio - sp.sqrt(D) * h / sp.sqrt(M * L)) == 0

phi = D**2 * h * sp.sqrt(M / L)
assert sp.simplify(phi / (D**2 * h) - sp.sqrt(M / L)) == 0

print("Roy--Waldschmidt critical-ledger checks: PASS")
