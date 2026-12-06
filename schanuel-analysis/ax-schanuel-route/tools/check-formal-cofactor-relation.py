import sympy as sp


t, Z = sp.symbols("t Z")
a, b, c, d = sp.symbols("a b c d", nonzero=True)

# Inverse ansatz t=A1 Z+A2 Z^2+A3 Z^3.
A1, A2, A3 = sp.symbols("A1 A2 A3")
t_of_Z = A1 * Z + A2 * Z**2 + A3 * Z**3
F1_sub = sp.expand(c * t_of_Z + d * t_of_Z**2)
equations = [sp.Eq(F1_sub.coeff(Z, degree), 1 if degree == 1 else 0)
             for degree in range(1, 4)]
solution = sp.solve(equations, [A1, A2, A3], dict=True)[0]

assert sp.simplify(solution[A1] - 1 / c) == 0
assert sp.simplify(solution[A2] + d / c**3) == 0
assert sp.simplify(solution[A3] - 2 * d**2 / c**5) == 0

g = sp.series(
    (a * t_of_Z + b * t_of_Z**2).subs(solution), Z, 0, 4
).removeO().expand()
expected = (
    a / c * Z
    + (b * c - a * d) / c**3 * Z**2
    + (2 * a * d**2 - 2 * b * c * d) / c**5 * Z**3
)
assert sp.simplify(g - expected) == 0

denominator_powers = []
for degree in range(1, 4):
    coefficient = sp.cancel(g.coeff(Z, degree))
    denominator = sp.denom(coefficient)
    denominator_powers.append(sp.degree(denominator, c))
assert denominator_powers == [1, 3, 5]

# Linear relation c F0-a F1 has no degree-one term.
F0 = a * t + b * t**2
F1 = c * t + d * t**2
assert sp.expand(c * F0 - a * F1).coeff(t, 1) == 0

print({
    "inverse": solution,
    "formal_relation_rhs": g,
    "denominator_powers": denominator_powers,
    "initial_cofactor": "c*Z0-a*Z1",
})
print("PASS: the formal leaf-image equation lifts the cofactor with moving denominators")
