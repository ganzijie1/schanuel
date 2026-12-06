"""Exact symbolic check for the cofactor wedge cancellation in Note 913."""
import sympy as sp


mu = sp.symbols("mu")
P0, P1, nu0, nu1, s0, s1 = sp.symbols("P0 P1 nu0 nu1 s0 s1")

G = P0 * nu1 - P1 * nu0
G_period = P0 * s1 - P1 * s0
assert sp.expand(G_period.subs({s0: nu0 + P0 * mu, s1: nu1 + P1 * mu}) - G) == 0

dP0, dP1, dnu0, dnu1, ds0, ds1, dmu = sp.symbols(
    "dP0 dP1 dnu0 dnu1 ds0 ds1 dmu"
)
dG = dP0 * nu1 + P0 * dnu1 - dP1 * nu0 - P1 * dnu0
dG_period = dP0 * s1 + P0 * ds1 - dP1 * s0 - P1 * ds0
subs = {
    s0: nu0 + P0 * mu,
    s1: nu1 + P1 * mu,
    ds0: dnu0 + dP0 * mu + P0 * dmu,
    ds1: dnu1 + dP1 * mu + P1 * dmu,
}
assert sp.expand(dG_period.subs(subs) - dG) == 0

print("cofactor wedge cancels the residual and its first jet: passed")
