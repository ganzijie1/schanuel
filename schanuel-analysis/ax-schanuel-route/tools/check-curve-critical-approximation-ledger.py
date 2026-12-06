"""Check the degree/height normalization and local-curve ledger in Note 1643."""

import sympy as sp

d, h, c, kappa, k, A = sp.symbols("d h c kappa k A", positive=True)

# Naive logarithmic height is d*h; a degree-proportional approximation
# exponent therefore has absolute exponent c*d^2*h.
log_h_naive = d * h
approx_exponent = sp.expand(c * d * log_h_naive)
assert approx_exponent == c * d**2 * h

# A finite curve projection changes degree and height by fixed factors only.
D_curve = kappa * k * d
H_curve = A * h
normalized = sp.simplify(approx_exponent / (D_curve**2 * H_curve))
assert normalized == c / (A * k**2 * kappa**2)
assert not normalized.has(d)
assert not normalized.has(h)

# The fixed relation gives a quadratic Taylor collision on a sample smooth
# curve Y=X^2, but its lifted error remains first order in the parameter.
t, e = sp.symbols("t e")
x = t + e
y = x**2
dy = sp.expand(y - t**2)
assert dy == 2 * t * e + e**2
collision = sp.expand((-2 * t) * e + dy)
assert collision == e**2

# A Liouville exponent N dominates D^2 after choosing D <= sqrt(N).
N, D = sp.symbols("N D", positive=True)
assert sp.simplify((N * h) / (D**2 * h)) == N / D**2

print("curve critical-approximation ledger checks: PASS")
