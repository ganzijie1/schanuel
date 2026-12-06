import sympy as sp


x = sp.symbols("x")

# Connection matrix columns in the basis (e0,e1,e2), after removing dlog(y).
B = sp.Matrix([
    [-1, 0, 1],
    [0, 0, -x],
    [0, -1, 0],
])

assert B[:, 0] == sp.Matrix([-1, 0, 0])
assert B[:, 1] == sp.Matrix([0, 0, -1])
assert B[:, 2] == sp.Matrix([1, -x, 0])

# The declared return to the boundary line has unit horizontality defect.
ell = sp.Matrix([[1, 0, 0]])
boundary_connection = -1
defect = boundary_connection * ell - ell * B
assert defect == sp.Matrix([[0, 0, -1]])

# Polynomial splitting equations have no solution through every tested degree.
for degree in range(0, 15):
    coeffs = sp.symbols(f"a0:{degree + 1}")
    u = sum(coeffs[i] * x**i for i in range(degree + 1))
    obstruction = sp.Poly(
        -sp.diff(u, x, 2) + 2 * sp.diff(u, x) + (x - 1) * u + 1,
        x,
    )
    equations = [sp.Eq(c, 0) for c in obstruction.all_coeffs()]
    assert sp.solve(equations, coeffs, dict=True) == []

print("checked marked Airy connection, unit return defect, and polynomial nonsplitting")

