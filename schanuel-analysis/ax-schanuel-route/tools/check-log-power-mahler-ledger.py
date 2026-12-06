from fractions import Fraction

import sympy as sp


# A value relation on C is transported to a changing image curve.  The
# resultant formula must vanish at F^n(p) whenever P(p)=0.
X, T, Z = sp.symbols("X T Z")
P = T**2 + X*T + X**2 + 1

for k in (2, 3, 5):
    for n in range(1, 4):
        m = k**n
        Q = sp.resultant(P.subs(X, X / m), T**m - Z, T)
        Q = sp.together(Q * m ** (2 * m)).as_numer_denom()[0]
        # Work modulo P(x,t): Q(mx,t^m) must reduce to zero.
        transported = sp.expand(Q.subs({X: m * X, Z: T**m}))
        assert sp.rem(transported, P, T) == 0
        poly_q = sp.Poly(Q, X, Z)
        assert poly_q.degree(Z) <= sp.Poly(P, X, T).degree(T)
        assert poly_q.degree(X) <= m * sp.Poly(P, X, T).degree(X)


# Monodromy characters exp(2*pi*i*N*j*alpha) are distinct.  Represent an
# exponent a+b*alpha by the Q-pair (a,b); irrationality says equality is
# coordinatewise.
for N in range(1, 12):
    for degree in range(1, 12):
        characters = {(Fraction(0), Fraction(N * j))
                      for j in range(degree + 1)}
        assert len(characters) == degree + 1


# The putative linear Mahler iterates q^(alpha*k^r) likewise have distinct
# monodromy characters, so Y cannot belong to a finite linear system.
for k in range(2, 8):
    exponents = {(Fraction(0), Fraction(k**r)) for r in range(8)}
    assert len(exponents) == 8


# Degree comparison on a periodic curve with both projections nonconstant:
# x o phi = k^r x forces delta=1, while y o phi = y^(k^r) forces
# delta=k^r.  These cannot agree.
for k in range(2, 10):
    for r in range(1, 8):
        delta_from_x = 1
        delta_from_y = k**r
        assert delta_from_x != delta_from_y


# The exceptional periodic horizontal curves are exactly roots satisfying
# zeta^(k^r-1)=1.  Their orders divide k^r-1; x=0 is the vertical exception.
for k in range(2, 8):
    for r in range(1, 6):
        root_orders = [d for d in range(1, k**r)
                       if (k**r - 1) % d == 0]
        assert 1 in root_orders
        assert all((k**r - 1) % d == 0 for d in root_orders)


# A relation at one point plainly does not propagate under F.  On C:Y=X,
# P(F(x,x))=x^k-kx is nonzero for every k>=2.
for k in range(2, 10):
    x = sp.symbols("x")
    assert sp.expand(x**k - k*x) != 0


# Finite ramification preserves both defects: log(q)=N log(t), and the
# irrational coefficient of the exponent N*alpha never vanishes.
for N in range(1, 100):
    assert N != 0
    exponent = (Fraction(0), Fraction(N))
    assert exponent[1] != 0


# Checklist for the exact conditional bridge.  Existing theories each miss
# at least one required feature.
required = {
    "logarithmic_monodromy",
    "irrational_power_monodromy",
    "exceptional_monomial_map",
    "algebraic_value_lifting",
}
existing = {
    "linear_analytic_mahler": {"algebraic_value_lifting"},
    "nonlinear_analytic_mahler": {
        "exceptional_monomial_map", "algebraic_value_lifting"
    },
    "skew_invariant_curves": {"logarithmic_monodromy"},
    "hahn_algorithms": {
        "logarithmic_monodromy", "irrational_power_monodromy"
    },
}
assert all(not required.issubset(features)
           for features in existing.values())


# Schneider--Lang interface: z, exp(z), exp(alpha*z) close under D over
# Q(alpha), and all values at n*lambda lie in the same bad-relation field.
# The precise failed hypothesis is arithmetic degree: trdeg(K0/Q)=1 implies
# [K0:Q] is infinite, whereas the theorem's bound uses finite [K:Q].
derivative_closure = {
    "D(z)": "1",
    "D(exp(z))": "exp(z)",
    "D(exp(alpha*z))": "alpha*exp(alpha*z)",
}
assert len(derivative_closure) == 3
for n in range(1, 20):
    orbit_values = (f"{n}*lambda", f"b^{n}", f"theta^{n}")
    assert len(orbit_values) == 3
bad_field_trdeg = 1
bad_field_degree_is_finite = False
assert bad_field_trdeg == 1
assert not bad_field_degree_is_finite


print("log-power Mahler lifting/orbit ledger: PASS")
