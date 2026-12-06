import sympy as sp


x, y, tate, s, t = sp.symbols("x y T s t")
mx = sp.Matrix([[1, 0], [x, tate]])
my = sp.Matrix([[1, 0], [y, tate]])
tensor = sp.kronecker_product(mx, my)

expected = sp.Matrix(
    [
        [1, 0, 0, 0],
        [y, tate, 0, 0],
        [x, 0, tate, 0],
        [x * y, x * tate, y * tate, tate**2],
    ]
)
assert tensor == expected

translated_product = sp.expand((x + s * tate) * (y + t * tate))
assert translated_product - x * y == (
    s * tate * y + t * tate * x + s * t * tate**2
)

print(tensor)
print("translated xy - xy =", translated_product - x * y)
