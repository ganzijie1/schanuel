import sympy as sp


z1, z2 = sp.symbols("z1 z2")
a, b, c, d = sp.symbols("a b c d")

# Higher terms are deliberately arbitrary enough to test that only the
# linear Jacobian controls the initial spatial shell.
F1 = a * z1 + b * z2 + z1**2 + 2 * z1 * z2
F2 = c * z1 + d * z2 + 3 * z1 * z2 + z2**2
A = sp.Matrix([[a, b], [c, d]])
Delta = sp.expand(A.det())
adj = A.adjugate()
G = (adj * sp.Matrix([F1, F2])).applyfunc(sp.expand)


def homogeneous_part(poly, degree):
    result = 0
    for monomial, coefficient in sp.Poly(poly, z1, z2).terms():
        if sum(monomial) == degree:
            result += coefficient * z1**monomial[0] * z2**monomial[1]
    return sp.expand(result)


assert homogeneous_part(G[0], 1) == sp.expand(Delta * z1)
assert homogeneous_part(G[1], 1) == sp.expand(Delta * z2)

degree_two = [sp.expand(G[0] ** 2), sp.expand(G[0] * G[1]), sp.expand(G[1] ** 2)]
expected = [Delta**2 * z1**2, Delta**2 * z1 * z2, Delta**2 * z2**2]
for actual, target in zip(degree_two, expected):
    assert sp.expand(homogeneous_part(actual, 2) - target) == 0

symbol_matrix = sp.diag(Delta**2, Delta**2, Delta**2)
assert sp.factor(symbol_matrix.det()) == sp.factor(Delta**6)

print({
    "Delta": Delta,
    "adjugate_coordinates": list(G),
    "degree_one_symbols": [homogeneous_part(v, 1) for v in G],
    "degree_two_symbol_determinant": sp.factor(symbol_matrix.det()),
})
print("PASS: adjugate leaf coordinates give the complete spatial shell without denominators")
