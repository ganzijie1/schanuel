import math

import sympy as sp


t, D = sp.symbols("t D")


def apply_poly_operator(poly_D, expr):
    poly = sp.Poly(sp.expand(poly_D), D)
    return sp.expand(
        sum(coeff * sp.diff(expr, t, degree)
            for (degree,), coeff in poly.terms())
    )


def audit(profile, target):
    coeffs = {}
    F = 0
    for b, A in profile.items():
        P = 0
        for a in range(A + 1):
            symbol = sp.symbols(f"c_{a}_{b}")
            coeffs[a, b] = symbol
            P += symbol * t**a
        F += sp.exp(b * t) * P

    A_target = profile[target]
    L = (D - target) ** A_target
    for c, A in profile.items():
        if c != target:
            L *= (D - c) ** (A + 1)
    L = sp.Poly(sp.expand(L), D)

    observed = sp.simplify(apply_poly_operator(L.as_expr(), F).subs(t, 0))
    multiplier = math.factorial(A_target)
    for c, A in profile.items():
        if c != target:
            multiplier *= (target - c) ** (A + 1)
    expected = sp.expand(multiplier * coeffs[A_target, target])

    integer_coeffs = [int(v) for v in L.all_coeffs()]
    gcd = 0
    for value in integer_coeffs:
        gcd = math.gcd(gcd, abs(value))

    assert observed == expected
    assert L.degree() == sum(A + 1 for A in profile.values()) - 1
    assert L.LC() == 1
    assert gcd == 1
    return {
        "profile": profile,
        "target": target,
        "operator": str(L.as_expr()),
        "multiplier": multiplier,
        "primitive_gcd": gcd,
    }


reports = [
    audit({-1: 1, 2: 0}, -1),
    audit({-2: 0, 0: 2, 3: 1}, 0),
    audit({-3: 1, 1: 3, 4: 0}, 1),
]

for report in reports:
    print(report)
print("PASS: exact top-mode extraction pays the factorial-resultant index")
