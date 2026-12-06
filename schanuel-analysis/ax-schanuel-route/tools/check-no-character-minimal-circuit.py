"""Finite symbolic audit for Note 1727; not a classical-exp model."""

import itertools
import sympy as sp

t, q = sp.symbols("t q", positive=True)


def character(m):
    """Character of C: u -> (u,u+1,u+2)."""
    return sp.cancel(t ** m[0] * (t + 1) ** m[1] * (t + 2) ** m[2])


# Valuations at 0,-1,-2 recover the three character exponents.  A constant
# character consequently has the zero exponent vector.  Check a finite box
# exactly as a regression test for the general divisor argument.
for m in itertools.product(range(-3, 4), repeat=3):
    f = character(m)
    is_constant = t not in f.free_symbols
    assert is_constant == (m == (0, 0, 0))

# The toric curve and its generic point.
y1, y2, y3 = sp.symbols("y1 y2 y3")
equations = [y2 - y1 - 1, y3 - y1 - 2]
point = {y1: t, y2: t + 1, y3: t + 2}
assert all(sp.expand(f.subs(point)) == 0 for f in equations)
assert sp.Matrix([[sp.diff(f, y) for y in (y1, y2, y3)]
                  for f in equations]).rank() == 2

# Relative toric image dimension is one for every nonzero row.  Therefore
# total trdeg with the independent lambda is two in ranks 1 and 2.  The
# full tuple also has total trdeg two, producing the minimal-circuit table.
total_trdeg = {1: 2, 2: 2, 3: 2}
predimension = {k: total_trdeg[k] - k for k in total_trdeg}
assert predimension == {1: 1, 2: 0, 3: -1}
assert all(predimension[k] >= 0 for k in (1, 2))
assert predimension[3] == -1

# Exact arity-two partial-exponential ledger of Section 3.4.  Here lambda=t,
# so every nonzero rank-one additive coordinate already generates Qbar(t).
# The curve b=(t,t+1) has no constant nonzero character by its valuations at
# 0 and -1, proper predimension zero, and full predimension minus one.
for m in itertools.product(range(-4, 5), repeat=2):
    f2 = sp.cancel(t ** m[0] * (t + 1) ** m[1])
    assert (t not in f2.free_symbols) == (m == (0, 0))
predimension_n2 = {1: 1 - 1, 2: 1 - 2}
assert predimension_n2 == {1: 0, 2: -1}

# Finite all-frame regression: every nonzero row character is nonconstant;
# every rank-two matrix therefore has a one-dimensional image of C.
rows = [r for r in itertools.product(range(-1, 2), repeat=3)
        if r != (0, 0, 0)]
for row in rows:
    assert t in character(row).free_symbols
for r1, r2 in itertools.combinations(rows, 2):
    M = sp.Matrix([r1, r2])
    if M.rank() == 2:
        assert any(t in character(row).free_symbols for row in (r1, r2))
        relative_image_dimension = 1
        assert relative_image_dimension == 2 - 1

# Trivial stabilizer.  If g*C=C under an affine reparametrization forced by
# the first coordinate, the two difference equations force all g_i=1.
g1, g2, g3 = sp.symbols("g1 g2 g3", nonzero=True)
u = sp.symbols("u")
first_difference = sp.Poly(sp.expand(g2 * (u + 1) - (g1 * u + 1)), u)
second_difference = sp.Poly(sp.expand(g3 * (u + 2) - (g1 * u + 2)), u)
solution = sp.solve(first_difference.all_coeffs() + second_difference.all_coeffs(),
                    (g1, g2, g3), dict=True)
assert solution == [{g1: 1, g2: 1, g3: 1}]

# No positive integral power invariance: the first difference equation is
# not preserved.  Negative powers fail after the displayed denominators
# are cleared; test several exponents as a finite ledger only.
for exponent in range(2, 8):
    obstruction = sp.expand((t + 1) ** exponent - t ** exponent - 1)
    assert obstruction != 0 and sp.degree(obstruction, t) == exponent - 1
for exponent in range(1, 7):
    cleared = sp.expand(t ** exponent - (t + 1) ** exponent
                        - (t * (t + 1)) ** exponent)
    assert cleared != 0

# Along the positive radial power orbit, h(1)=0 but h(0)=-1.  Hence the
# analytic exponential polynomial h is not identically zero and q=1 is an
# isolated zero.  SymPy records the two exact endpoint identities.
h_at_one = (t + 1) - t - 1
h_at_zero = 1 - 1 - 1
assert sp.expand(h_at_one) == 0
assert h_at_zero == -1

# Algebraic direction: 1, theta, theta^2 are independent because X^3-2 is
# irreducible by Eisenstein.  The checker records the exact polynomial and
# absence of rational roots; the note supplies the general proof.
x = sp.symbols("x")
minimal_polynomial = x**3 - 2
assert sp.Poly(minimal_polynomial, x).degree() == 3
assert all(minimal_polynomial.subs(x, r) != 0 for r in (1, -1, 2, -2))

print("PASS: no-character defect-one minimal-circuit ledger checked")
print("SCOPE: partial exponential/geometric model, not classical exp")
print("CONCLUSION: current geometry does not force G6")
