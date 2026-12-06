from sympy import Poly, Symbol, diff, exp, expand, factorial, series


X, Y, T, Z, a, b = (Symbol(name) for name in "X Y T Z a b".split())


def delta(poly):
    return expand(diff(poly, X) + Y * diff(poly, Y))


def check_translation():
    polynomial = 3 * X**2 * Y + 2 * X - 5 * Y**2 + 7
    translated = Poly(expand(polynomial.subs({X: a + T, Y: b * Z})), T, Z)
    assert all(coefficient.as_poly(a, b) is not None for coefficient in translated.coeffs())
    assert any(coefficient.has(a) for coefficient in translated.coeffs())
    assert any(coefficient.has(b) for coefficient in translated.coeffs())


def check_translation_can_descend_with_stabilizer():
    # V: Y=1 is stabilized by additive translations.  At the transcendental
    # exponential point (2*pi*i,1), translation back to the identity leaves
    # Z-1 over Q; dependence on the translating point is not universal.
    equation = Y - 1
    translated = expand(equation.subs({X: a + T, Y: Z}))
    assert translated == Z - 1
    assert not translated.has(a, b)


def check_horizontal_taylor():
    polynomial = X**2 * Y + 2 * Y**2 - X
    direct = series(polynomial.subs({X: a + T, Y: b * exp(T)}), T, 0, 5).removeO().expand()
    iterate = polynomial
    predicted = 0
    for order in range(5):
        predicted += iterate.subs({X: a, Y: b}) * T**order / factorial(order)
        iterate = delta(iterate)
    assert expand(direct - predicted) == 0


if __name__ == "__main__":
    check_translation()
    check_translation_can_descend_with_stabilizer()
    check_horizontal_taylor()
    print("PASS: translated coefficients and horizontal Taylor formula")
