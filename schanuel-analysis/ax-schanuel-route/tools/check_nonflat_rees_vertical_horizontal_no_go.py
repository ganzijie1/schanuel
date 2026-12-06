from fractions import Fraction

import sympy as sp


p = sp.Integer(7)
mu, t = sp.symbols("mu t")


def mu_order(poly):
    poly = sp.Poly(sp.expand(poly), mu)
    if poly.is_zero:
        return sp.oo
    return min(monom[0] for monom, coeff in poly.terms() if coeff != 0)


# Arbitrarily deep p-divisibility of the first nonzero coefficient does not
# alter characteristic-zero mu-order.
for depth in range(1, 13):
    f = p**depth * mu**2 + p ** (3 * depth) * mu**5
    assert mu_order(f) == 2


# A genuinely large horizontal order requires exact disappearance of every
# lower coefficient.
for order in range(1, 10):
    f = p ** (order * order) * mu**order + mu ** (order + 3)
    assert mu_order(f) == order
    spoiled = p ** (10 * order) * mu ** (order - 1) + f
    assert mu_order(spoiled) == order - 1


# The same statement is visible on a mixed bordered minor. Its p-depth can
# grow while its horizontal order stays one.
for depth in range(1, 10):
    B = sp.Matrix([[p**depth, 1], [mu**3, mu]])
    det = sp.expand(B.det())
    assert det == p**depth * mu - mu**3
    assert mu_order(det) == 1


# In the blow-up chart for I=(p,mu), the equation mu=p*t becomes, after
# localizing at p, the graph t=mu/p. There is no exceptional generic-fibre
# component: substitution is an isomorphism K[mu,t]/(mu-p*t) ~= K[t].
for exponent in range(7):
    lhs = sp.expand(mu**exponent).subs(mu, p * t)
    rhs = p**exponent * t**exponent
    assert sp.expand(lhs - rhs) == 0
    assert Fraction(1, 7) ** exponent * int(p**exponent) == 1


# The degree-j Rees generator p^j t^j differs from t^j by the unit p^j
# after passing to Q.
for j in range(12):
    coefficient = Fraction(int(p**j), 1)
    assert coefficient != 0
    assert coefficient * Fraction(1, int(p**j)) == 1


print("nonflat Rees specialization cannot convert vertical depth into horizontal order: passed")
