#!/usr/bin/env python3
"""Exact regression checks for Note 1662."""
import sympy as sp

x, a = sp.symbols("x a")


def matrix(r, S, T, start, alpha):
    cols = [(i, j) for i in range(r) for j in range(r)]
    rows = [
        [(i + j * alpha) ** t * 2 ** (i * n) * x ** (j * n)
         for i, j in cols]
        for n in range(start, start + S) for t in range(T)
    ]
    return sp.Matrix(rows)


def cofactors(M):
    assert M.cols == M.rows + 1
    out = []
    for omit in range(M.cols):
        keep = [j for j in range(M.cols) if j != omit]
        out.append(sp.Poly(M[:, keep].det(method="domain-ge"), x))
    g = out[0]
    for c in out[1:]:
        g = sp.gcd(g, c)
    return out, g


# The symbolic 2 x 2 value block and its primitive kernel.
C, g = cofactors(matrix(2, 3, 1, 0, a))
assert sp.monic(g).as_expr() == x - 1
primitive = [sp.factor(c.as_expr() / g.as_expr()) for c in C]
expected = [
    -2*x*(x-2), 2*(2*x-1), x*(2*x-1), 2-x
]
ratios = [sp.cancel(primitive[i] / expected[i]) for i in range(4)]
assert all(sp.cancel(z / ratios[0]) == 1 for z in ratios)

# Moving the first centre adds boundary content but does not lower degree.
C1, g1 = cofactors(matrix(2, 3, 1, 1, a))
assert sp.expand(sp.monic(g1).as_expr() - x*(x-1)) == 0
assert max(c.degree() - g1.degree() for c in C1) == 3

# One-centre symbolic Hermite block.
C2, g2 = cofactors(matrix(2, 1, 3, 1, a))
assert g2.degree() == 1
assert [c.degree() - g2.degree() for c in C2] == [1, 0, 1, 0]

# Three small numerical-alpha ledgers.  Alpha=10 avoids frequency collision.
for data, gde, raw, prim in [
    ((3, 2, 4, 0), 4, [7,7,6]*3, [3,3,2]*3),
    ((3, 4, 2, 0), 12, [20,19,17]*3, [8,7,5]*3),
    ((3, 8, 1, 0), 32, [45,43,38]*3, [13,11,6]*3),
]:
    cc, gg = cofactors(matrix(*data, sp.Integer(10)))
    assert gg.degree() == gde
    assert [z.degree() for z in cc] == raw
    assert [z.degree() - gde for z in cc] == prim

# Abstract proof identity: minor valuation is total edge weight minus incidence.
weights = {(0,1): 2, (0,2): 1, (1,2): 3, (1,3): 1}
vertices = range(4)
E = sum(weights.values())
inc = {u: sum(w for edge, w in weights.items() if u in edge) for u in vertices}
minor_v = {u: E-inc[u] for u in vertices}
g_v = min(minor_v.values())
assert g_v == E-max(inc.values())
assert all(minor_v[u]-g_v == max(inc.values())-inc[u] for u in vertices)

print("Hermite Smith/Fitting ledger checks passed")
