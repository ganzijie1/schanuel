"""Verify the Serre-derivative interface between Q and the endpoint boundary."""

import sympy as sp


X, Y, lam = sp.symbols("X Y lam")

E4 = X**2 - X * Y + Y**2
Q = -2 * X**3 + 3 * X**2 * Y + 3 * X * Y**2 - 2 * Y**3
E6 = sp.Rational(1, 2) * (X + Y) * (2 * X - Y) * (X - 2 * Y)
assert sp.expand(Q + 2 * E6) == 0

# Ramanujan: D E6=(E2 E6-E4^2)/2.  Therefore the weight-six
# Serre derivative D_6=D-(6/12)E2 sends Q=-2E6 to E4^2.
E2 = sp.symbols("E2")
D_E6 = (E2 * E6 - E4**2) / 2
serre_Q = sp.expand(-2 * D_E6 - sp.Rational(1, 2) * E2 * Q)
assert sp.expand(serre_Q - E4**2) == 0

# The output is primitive in the integral theta polynomial ring.
coefficients = sp.Poly(E4**2, X, Y).coeffs()
assert sp.gcd_list(coefficients) == 1

# In the affine chart X=1, D_s lambda=(1/2)lambda(1-lambda).
# Here s is the modular variable at which X=theta_3(s)^4.
b = sp.Rational(-1, 2)
affine_E4 = lam**2 - lam + 1
affine_Q = -2 + 3 * lam + 3 * lam**2 - 2 * lam**3
V_lam = sp.Rational(1, 2) * lam * (1 - lam)
assert affine_E4.subs(lam, b) == sp.Rational(7, 4)
assert affine_Q.subs(lam, b) == sp.Rational(-5, 2)
assert V_lam.subs(lam, b) == sp.Rational(-3, 8)

# F'_t(1)=log(864)/3 and lambda=-1+t/2, so
# dF/dlambda=2 log(864)/3.  At H(b)=0 the E4^2 H term disappears.
V_F_over_log864 = sp.simplify(V_lam.subs(lam, b) * sp.Rational(2, 3))
boundary_over_log864 = sp.simplify(
    affine_Q.subs(lam, b) * V_F_over_log864
)
assert V_F_over_log864 == sp.Rational(-1, 4)
assert boundary_over_log864 == sp.Rational(5, 8)

print("Serre derivative sends Q to primitive E4^2 and reads 5 log(864)/8 at the target")
