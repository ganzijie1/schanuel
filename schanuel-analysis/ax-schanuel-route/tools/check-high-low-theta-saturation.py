from fractions import Fraction
from math import ceil

import sympy as sp


def vtheta(expr, theta):
    p = sp.Poly(sp.cancel(expr), theta)
    return min(m[0] for m, c in p.terms() if c)


def packet(T, r, ell, alpha=sp.sqrt(2), b=2):
    theta = sp.symbols("Theta")
    cols = [(i, j) for j in range(r) for i in range(r)]
    beta = lambda c: sp.Rational(c[0]) + alpha * c[1]
    assert len({beta(c) for c in cols}) == len(cols)

    L = cols[:ell]
    high = sorted(cols, key=lambda c: (-c[1], c[0]))
    H = high[:T]
    assert set(L).isdisjoint(H)
    q = (T - 1) // r
    h0 = r - ceil(T / r)
    d = h0 - q
    assert d > 0
    assert max(c[1] for c in L) <= q
    assert min(c[1] for c in H) >= h0

    def V(Z, rows):
        return sp.Matrix([[beta(c) ** t for c in Z] for t in range(rows)])

    def D(Z):
        return sp.diag(*[sp.Rational(b) ** c[0] * theta ** c[1] for c in Z])

    VH, VLt = V(H, T), V(L, T)
    VHl, VL = V(H, ell), V(L, ell)
    A = VL * D(L)
    B = VHl * D(H) * VH.inv() * VLt
    E = sp.simplify(A.inv() * B)
    assert min(vtheta(x, theta) for x in E) >= d

    S = A - B
    assert sp.simplify(S - A * (sp.eye(ell) - E)) == sp.zeros(ell)

    K = ceil((q + 1) / d) - 1
    G = sum((E ** k for k in range(K + 1)), sp.zeros(ell))
    err = sp.simplify((sp.eye(ell) - E) * G - sp.eye(ell))
    nonzero = [x for x in err if x != 0]
    assert not nonzero or min(vtheta(x, theta) for x in nonzero) >= q + 1
    return q, h0, d, K + 1


assert packet(3, 4, 1) == (0, 3, 3, 1)
assert packet(3, 4, 3) == (0, 3, 3, 1)
assert packet(5, 4, 4) == (1, 2, 1, 2)

for delta_num in (1, 2, 4):
    delta = Fraction(delta_num, 2)
    depths = []
    for r in range(8, 80):
        T = (r * r * delta.denominator) // (2 * delta.denominator + delta.numerator)
        if T < 1:
            continue
        q = (T - 1) // r
        h0 = r - ceil(T / r)
        d = h0 - q
        if d > 0:
            depths.append(ceil((q + 1) / d))
    assert depths and max(depths[-20:]) <= ceil(Fraction(4, 1) / delta) + 2

print("high-low Theta-saturation checks passed")
