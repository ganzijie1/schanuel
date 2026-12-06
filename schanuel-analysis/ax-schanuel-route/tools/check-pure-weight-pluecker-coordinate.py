import itertools

import sympy as sp


x, y, z, u = sp.symbols("x y z u")

P1 = x**2 * y + 2 * x * y + y**2
P2 = x * y**2 + y + 1


def translate(poly):
    return sp.expand(poly.subs({x: x + z, y: u * y}, simultaneous=True))


T = [translate(P1), translate(P2)]
monomials = sorted(
    set().union(*(sp.Poly(f, x, y).monoms() for f in T)),
    reverse=True,
)

reports = []
for left, right in itertools.combinations(monomials, 2):
    matrix = sp.Matrix([
        [sp.Poly(f, x, y).coeff_monomial(left),
         sp.Poly(f, x, y).coeff_monomial(right)]
        for f in T
    ])
    determinant = sp.expand(matrix.det())
    if determinant == 0:
        continue
    target_weight = left[1] + right[1]
    balanced = sp.cancel(determinant / u**target_weight)
    assert u not in balanced.free_symbols
    reports.append({
        "target": (left, right),
        "weight": target_weight,
        "coordinate": str(determinant),
        "balanced": str(sp.expand(balanced)),
    })

leading_target = ((2, 1), (1, 2))
leading = next(r for r in reports if r["target"] == leading_target)
assert sp.expand(sp.sympify(leading["balanced"])) == 1
assert any(z in sp.sympify(r["balanced"]).free_symbols for r in reports)

print({"nonzero_coordinates": len(reports), "sample": reports[:6]})
print("PASS: every fixed Pluecker coordinate is one character times a polynomial")
