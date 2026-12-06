import sympy as sp


z, x1, x2, q, u1, u2 = sp.symbols("Z X1 X2 q u1 u2")
p = x1 * x2 - q

translated = sp.expand(p.subs({x1: x1 + z * u1, x2: x2 + z * u2}, simultaneous=True))
expected = p + z * x2 * u1 + z * x1 * u2 + z**2 * u1 * u2
assert sp.expand(translated - expected) == 0

delta1 = z * sp.diff(p, x1)
delta2 = z * sp.diff(p, x2)
assert delta1 == z * x2
assert delta2 == z * x1

print("Delta(P) =", translated)
print("delta_1(P) =", delta1)
print("delta_2(P) =", delta2)
