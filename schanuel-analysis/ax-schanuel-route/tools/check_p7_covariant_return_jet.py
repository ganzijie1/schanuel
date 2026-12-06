"""Exact low-order covariant-return cancellation for Note 861."""

import sympy as sp


pi = sp.symbols("pi")

g22 = -sp.Rational(880, 81) * pi**2
c2 = (
    -sp.Rational(440, 81) * pi**2
    + sp.Rational(88, 27) * pi**3
    - sp.Rational(11, 9) * pi**4
    + sp.Rational(1, 3) * pi**5
)
c2_prime = (
    -sp.Rational(880, 243) * pi**2
    + sp.Rational(440, 81) * pi**3
    - sp.Rational(88, 27) * pi**4
    + sp.Rational(11, 9) * pi**5
)

rho = sp.series(c2 / g22, pi, 0, 4).removeO()
rho_prime = sp.series(c2_prime / g22, pi, 0, 4).removeO()

assert rho == (
    sp.Rational(1, 2)
    - sp.Rational(3, 10) * pi
    + sp.Rational(9, 80) * pi**2
    - sp.Rational(27, 880) * pi**3
)
assert rho_prime == (
    sp.Rational(1, 3)
    - sp.Rational(1, 2) * pi
    + sp.Rational(3, 10) * pi**2
    - sp.Rational(9, 80) * pi**3
)

beta = -sp.Rational(1, 3)
covariant_return = sp.expand(beta + rho_prime + pi * rho)
assert sp.series(covariant_return, pi, 0, 4).removeO() == 0

print("p=7 first covariant return jet cancels exactly: passed")
