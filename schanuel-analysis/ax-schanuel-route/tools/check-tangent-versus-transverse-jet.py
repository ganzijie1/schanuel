import sympy as sp


q, x = sp.symbols("q x")
H = x - q


def tangent(expr):
    return sp.expand(sp.diff(expr, q) + sp.diff(expr, x))


def transverse(expr):
    return sp.expand(sp.diff(expr, x))


assert tangent(H) == 0
assert transverse(H) == 1

# Reduction to the diagonal x=q.
def on_diagonal(expr):
    return sp.expand(expr.subs(x, q))


assert on_diagonal(H) == 0
assert on_diagonal(tangent(H)) == 0
assert on_diagonal(transverse(H)) == 1

# H and H+(x-q)^2 define the same zero class modulo I, but more generally
# multiplying the representative by an ambient coefficient changes its
# transverse conormal coefficient along the diagonal.
H_same_zero_class = (1 + q) * H
assert on_diagonal(H_same_zero_class) == 0
assert on_diagonal(transverse(H_same_zero_class)) == q + 1

# A tangent derivation preserves every tested multiple of the diagonal ideal.
for multiplier in [1, q, x, q * x, q**2 + x]:
    element = sp.expand(multiplier * H)
    assert on_diagonal(tangent(element)) == 0

print({
    "zero_class": H,
    "tangent_derivative": tangent(H),
    "transverse_derivative": transverse(H),
    "changed_transverse_coefficient": on_diagonal(transverse(H_same_zero_class)),
})
print("PASS: tangent derivatives descend to the diagonal quotient; transverse jets are conormal data")
