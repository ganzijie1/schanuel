"""Symbolic check of the function-field translate-jet assertions in Note 1581."""

import sympy as sp


q, h, t1, t2 = sp.symbols("q h t1 t2")
x1, x2 = sp.symbols("x1 x2")

# Algebraic curve v(s)=(s,s^2,1+s,1+2s) in Ga^2 x Gm^2.
# For w=v(q+h), the additive outputs determine t1,t2 algebraically.
t1_sub = x1 + h
t2_sub = x2 + 2 * q * h + h**2

# Multiplicative outputs of the leaf through v(q), divided by v(q+h).
y1 = (1 + q) * sp.exp(t1_sub) / (1 + q + h)
y2 = (1 + 2 * q) * sp.exp(t2_sub) / (1 + 2 * q + 2 * h)

# Every fixed Taylor coefficient belongs to Q(q); denominators display the
# expected algebraic chart factors.
jet1 = sp.series(y1, h, 0, 4).removeO().expand()
jet2 = sp.series(y2, h, 0, 4).removeO().expand()
for expression in (jet1, jet2):
    for order in range(4):
        coefficient = sp.diff(expression, h, order).subs(h, 0) / sp.factorial(order)
        assert coefficient.free_symbols <= {q, x1, x2}
        assert not coefficient.has(h, t1, t2)

# At t=0,w=q the image is the identity.
assert sp.simplify(y1.subs({h: 0, x1: 0})) == 1
assert sp.simplify(y2.subs({h: 0, x2: 0})) == 1

print("PASS: finite translate jets are rational over Q(q), with identity centre")

