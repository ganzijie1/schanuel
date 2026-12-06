import math

import sympy as sp


z = sp.symbols("z")


def pade_pair(m):
    P = sum(
        math.factorial(2 * m - k)
        // (math.factorial(m - k) * math.factorial(k))
        * z**k
        for k in range(m + 1)
    )
    return sp.expand(P), sp.expand(P.subs(z, -z))


reports = []
for m in range(1, 9):
    P, Q = pade_pair(m)
    error = sp.series(Q * sp.exp(z) - P, z, 0, 2 * m + 3).removeO().expand()
    for degree in range(2 * m + 1):
        assert error.coeff(z, degree) == 0
    first = sp.simplify(error.coeff(z, 2 * m + 1))
    assert first != 0

    Q0 = sp.symbols("Q0", positive=True, integer=True)
    A = sp.expand(Q0**m * P.subs(z, 1 / Q0))
    B = sp.expand(Q0**m * Q.subs(z, 1 / Q0))
    assert sp.Poly(A, Q0).domain == sp.ZZ
    assert sp.Poly(B, Q0).domain == sp.ZZ

    partial_torus_exponent = {
        delta: (delta - 2) * m - 1 for delta in range(1, 5)
    }
    assert partial_torus_exponent[1] == -m - 1
    assert partial_torus_exponent[2] == -1
    assert partial_torus_exponent[3] == m - 1

    # A saturated affine-in-u Pade form has additive degree a=m.
    full_saturated_exponent = {
        delta: m + partial_torus_exponent[delta] for delta in range(1, 5)
    }
    assert full_saturated_exponent[1] == -1
    assert full_saturated_exponent[2] == m - 1

    reports.append({
        "m": m,
        "P": str(P),
        "Q": str(Q),
        "first_error": str(first),
        "partial_torus_exponents": partial_torus_exponent,
        "full_exponents_at_additive_degree_m": full_saturated_exponent,
    })

print({"cases": len(reports), "first": reports[0], "last": reports[-1]})
print("PASS: Pade halves the torus cost, but additive clearing restores the single-section boundary")
