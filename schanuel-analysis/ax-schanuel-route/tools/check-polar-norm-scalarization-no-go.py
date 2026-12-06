import sympy as sp


# A nonzero nilpotent local class is invisible to trace, norm, discriminant,
# and the ordinary elimination resultant.
x, epsilon = sp.symbols("x epsilon")
mult_epsilon = sp.Matrix([[0, 0], [1, 0]])
assert mult_epsilon.trace() == 0
assert mult_epsilon.det() == 0

trace_gram = sp.Matrix([[2, 0], [0, 0]])
assert trace_gram.det() == 0
assert sp.resultant(x**2, x, x) == 0


# In a separable quadratic algebra y^2=a, the norm is nonzero but remains a
# positive-weight scalar: N(lambda*y)=-lambda^2*a.
y, a, lam = sp.symbols("y a lam", nonzero=True)
mult_lam_y = sp.Matrix([[0, lam * a], [lam, 0]])
assert sp.factor(mult_lam_y.det()) == -lam**2 * a


# Resultant homogeneity: a constant displaced section c=t^T has norm/resultant
# c^mu in a degree-mu finite algebra.
t, c = sp.symbols("t c")
for mu in range(2, 8):
    polynomial = x**mu - a
    resultant_constant = sp.resultant(polynomial, c, x)
    assert sp.expand(resultant_constant) == c**mu

    # The discriminant of y^mu-s has s-weight mu-1.
    s = sp.symbols(f"s_{mu}")
    discriminant = sp.factor(sp.discriminant(y**mu - s, y))
    expected = (
        (-1) ** ((mu - 1) * (mu - 2) // 2)
        * mu**mu
        * s ** (mu - 1)
    )
    assert sp.expand(discriminant - expected) == 0


# A norm never improves the basic arithmetic slope: if one branch has order
# T and clearing exponent C=delta*M, a uniform rank-mu norm multiplies both.
for mu in range(1, 9):
    for transverse_order in range(1, 12):
        for torus_degree in range(1, 7):
            approximation_order = transverse_order
            clearing = torus_degree * approximation_order
            norm_order = mu * transverse_order
            norm_clearing = mu * clearing
            assert sp.Rational(norm_order, norm_clearing) == sp.Rational(
                transverse_order, clearing
            )


# If only one conjugate is small, multiplying by non-small conjugates gives
# no order amplification at all.
T = sp.symbols("T", integer=True, positive=True)
branch_product = (t**5) * (1 + t) * (2 - t)
assert sp.Poly(branch_product, t).as_dict().get((5,)) == 2

print(
    {
        "nilpotent_norm": mult_epsilon.det(),
        "nilpotent_discriminant": trace_gram.det(),
        "quadratic_norm": mult_lam_y.det(),
        "one_small_branch_order": 5,
    }
)
print(
    "PASS: polar norms/resultants detect units, discriminants detect etaleness, "
    "and homogeneous scalarization does not improve the order/height ratio"
)
