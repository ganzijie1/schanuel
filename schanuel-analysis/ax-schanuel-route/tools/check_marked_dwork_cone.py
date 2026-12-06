"""Exact symbolic checks for Note 802.

This checks the strict inverse-Frobenius chain identity and the marked
monomial reduction relation.  It is a regression test, not an integrality
or nonvanishing proof for the infinite overconvergent reduction.
"""

import sympy as sp


z, a, ap, pi = sp.symbols("z a ap pi", nonzero=True)
p = 5
w = sp.symbols("w")

f = z**3 + a * z
fp = z ** (3 * p) + ap * z**p
g = 1 + w + 2 * w**2 + 3 * w**4
E = sp.exp(-pi * f + pi * fp)
B0g = E * g.subs(w, z**p)


def D_a(h):
    return sp.expand(z * sp.diff(h, z) + pi * (3 * z**3 + a * z) * h)


def D_ap(h):
    return sp.expand(w * sp.diff(h, w) + pi * (3 * w**3 + ap * w) * h)


lhs = sp.simplify(D_a(B0g))
rhs = sp.simplify(p * E * D_ap(g).subs(w, z**p))
assert sp.simplify(lhs - rhs) == 0

# Evaluation at the Frobenius-fixed marked point is exactly multiplication
# by F(a,1)^(-1).
b = sp.exp(-pi * (1 + a) + pi * (1 + ap))
assert sp.simplify(B0g.subs(z, 1) - b * g.subs(w, 1)) == 0

# The relative differential of z^n gives the single reduction rule used in
# the note; `e0` records evaluation z^n|_{z=1}=1.
e0 = sp.symbols("e0")
for n in range(10):
    Dz_n = D_a(z**n)
    expected = n * z**n + pi * (3 * z ** (n + 3) + a * z ** (n + 1))
    assert sp.expand(Dz_n - expected) == 0
    relative_relation = sp.expand(Dz_n + e0)
    assert sp.expand(relative_relation - (expected + e0)) == 0

print("marked Dwork cone checks passed")
