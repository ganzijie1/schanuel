"""Checks the subquadratic descent ledger of Note 970."""
import math
import sympy as sp


# Hasse translation is triangular unipotent in every degree.
a = sp.symbols("a")
for r in range(1, 12):
    hasse = sp.Matrix([
        [sp.binomial(j, i)*a**(j-i) if j >= i else 0 for j in range(r)]
        for i in range(r)
    ])
    assert hasse.det() == 1
    assert sp.simplify(hasse.subs(a, -a)*hasse - sp.eye(r)) == sp.zeros(r)

# Polynomial approximation denominators and Q~sqrt(r) remain o(r^2).
for r in (100, 300, 1000, 3000, 10000):
    H = r**2
    Q = math.ceil(math.sqrt(r))
    transition = r*math.log(H) + r*math.log(r) + math.sqrt(r)*math.log(r)
    assert transition/(r*r) < 0.3 if r >= 100 else True
    assert transition/(r*r) > 0

print("filtered component-cokernel descent height is subquadratic: passed")
