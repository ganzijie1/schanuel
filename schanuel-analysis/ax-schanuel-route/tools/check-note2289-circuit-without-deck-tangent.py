import sympy as sp

t, u = sp.symbols("t u")
T, X1, X2, Y1, Y2 = sp.symbols("T X1 X2 Y1 Y2")

param = {T: t, X1: u, Y1: t + u, X2: t * u, Y2: t - u}
f = [Y1 - T - X1, Y2 - T + X1, X2 - T * X1]
assert all(sp.expand(g.subs(param)) == 0 for g in f)

# Each grouped deletion recovers the missing parameter u.
assert sp.expand((T - Y2).subs(param) - u) == 0
assert sp.expand((T * (T - Y2)).subs(param) - param[X2]) == 0
assert sp.expand(X1.subs(param) - u) == 0

# Q-linear independence of T, X1, X2 follows from distinct monomials.
a, b, c = sp.symbols("a b c")
poly = sp.Poly((a * T + b * X1 + c * X2).subs(param), t, u)
assert set(poly.monoms()) == {(1, 0), (0, 1), (1, 1)}

jx = sp.Matrix([[sp.diff(g, x) for x in (X1, X2)] for g in f])
assert jx.extract([0, 2], [0, 1]).det() == -1
assert jx.rank() == 2

print("Note 2289 verified: deletion circuit holds and the additive Jacobian has unit full-rank minor.")
