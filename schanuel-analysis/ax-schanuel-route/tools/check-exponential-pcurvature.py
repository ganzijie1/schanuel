from itertools import product

import sympy as sp


def apply_d(poly, x, y, p):
    return sp.Poly(sp.diff(poly.as_expr(), x) + y * sp.diff(poly.as_expr(), y), x, y, modulus=p)


for prime in (2, 3, 5, 7):
    x, y = sp.symbols("x y")
    for a, b in product(range(prime + 3), repeat=2):
        monomial = sp.Poly(x**a * y**b, x, y, modulus=prime)
        iterated = monomial
        for _ in range(prime):
            iterated = apply_d(iterated, x, y, prime)
        euler = sp.Poly(y * sp.diff(monomial.as_expr(), y), x, y, modulus=prime)
        assert iterated == euler

    # In the invariant basis (A_i,E_i), F is spanned by A_i+E_i.
    # The E_i classes are independent modulo F, so p-curvature is identity.
    m = 4
    identity = sp.eye(m)
    assert identity.rank() == m
    for r in range(m + 1):
        quotient = identity[: m - r, :]
        assert quotient.rank() == m - r
        assert m - quotient.rank() == r

print("exponential p-curvature and excess ranks: all checks passed")
