import sympy as sp


a = sp.symbols("a", nonzero=True)
f11, f12, f21, f22 = sp.symbols("f11 f12 f21 f22")
c1, c2 = sp.symbols("c1 c2")
F = sp.Matrix([[f11, f12], [f21, f22]])
c = sp.Matrix([[c1, c2]])
Phi = sp.Matrix([[a, c1, c2], [0, f11, f12], [0, f21, f22]])
ell = sp.Matrix([[1, 0, 0]])
inclusion = sp.Matrix([1, 0, 0])

for n in range(1, 7):
    kappa = a ** (-n) * ell * (Phi**n) - ell
    assert sp.simplify((kappa * inclusion)[0]) == 0
    if n < 6:
        kappa_next = a ** (-(n + 1)) * ell * (Phi ** (n + 1)) - ell
        quotient_difference = (kappa_next - kappa)[0, 1:3]
        expected = a ** (-(n + 1)) * c * (F**n)
        assert all(
            sp.simplify(v) == 0 for v in (quotient_difference - expected)
        )

print("checked framed commutator descent and consecutive quotient identity")

