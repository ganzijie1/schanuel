import sympy as sp


T = sp.symbols("T")

# On Gm-hat, division by the tangent factor leaves the same simple ideal.
for m in range(2, 20):
    multiplication = sp.expand((1 + T) ** m - 1)
    normalized = sp.expand(multiplication / m)
    assert multiplication.coeff(T, 1) == m
    assert normalized.coeff(T, 1) == 1
    assert sp.rem(normalized, T) == 0

print("checked ordinary Igusa isogeny normalization retains the simple zero")

