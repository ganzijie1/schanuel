import sympy as sp


delta, A = sp.symbols("delta A", nonzero=True)
n1, n2, degree = 2, 3, 4
S = n1 + n2
d1, v1, d2, v2 = sp.symbols("d1 v1 d2 v2")


def kernel(D, V, n):
    return sum(sp.Rational((-1) ** (j + 1), j) * D**j * V ** (n - j)
               for j in range(1, n + 1))


W1 = (delta * v1) ** n1
W2 = (delta * v2) ** n2
Z1 = -kernel(delta * d1, delta * v1, n1)
Z2 = -kernel(delta * d2, delta * v2, n2)
Omega = W1 * W2
T1, T2 = Z1 * W2, Z2 * W1

# Homogeneous sample P^h(S,T)=S^4+S^3 T1+S^2 T1 T2+T2^4.
R = (A * Omega) ** degree + (A * Omega) ** 3 * T1
R += (A * Omega) ** 2 * T1 * T2 + T2**degree
reduced = sp.simplify(R / delta ** (S * degree))
assert not reduced.has(delta)
assert sp.expand(R - delta ** (S * degree) * reduced) == 0

# The baseline reservoir has exactly the same determinant character.
baseline = (A * Omega) ** degree
assert sp.simplify(baseline / delta ** (S * degree)).has(delta) is False

print("note2241 adjugate determinant character cancellation verified")
