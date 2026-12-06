import sympy as sp


a = sp.symbols("a", nonzero=True)
f11, f12, f21, f22 = sp.symbols("f11 f12 f21 f22")
c1, c2 = sp.symbols("c1 c2")
F = sp.Matrix([[f11, f12], [f21, f22]])
c = sp.Matrix([[c1, c2]])

Phi = sp.Matrix([
    [a, c1, c2],
    [0, f11, f12],
    [0, f21, f22],
])

for n in range(1, 7):
    power_n = Phi**n
    C_n = power_n[0, 1:3]
    expected = sp.zeros(1, 2)
    for j in range(n):
        expected += a ** (n - 1 - j) * c * (F**j)
    assert all(sp.expand(v) == 0 for v in (C_n - expected))

    power_next = Phi ** (n + 1)
    u_n = a ** (-n) * C_n
    u_next = a ** (-(n + 1)) * power_next[0, 1:3]
    telescoped = a ** (-(n + 1)) * c * (F**n)
    assert all(sp.simplify(v) == 0 for v in (u_next - u_n - telescoped))

print("checked normalized relative Frobenius telescoping through level 6")

