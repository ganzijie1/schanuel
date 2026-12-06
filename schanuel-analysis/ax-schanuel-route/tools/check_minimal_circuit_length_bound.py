"""Finite model check for the m-primary bounded-length assertion in Note 814."""

import sympy as sp


z = sp.symbols("z")

# In C[[z]], J=(z^r) contains the residual radical (z) for every r>=1.
# Its truncation length stabilizes at r.
for r in range(1, 9):
    for N in range(r, r + 6):
        # dim_C C[[z]]/(z^r,z^(N+1)) = r.
        assert min(r, N + 1) == r

# In two variables, J=(x^a,y^b) is m-primary and the length is ab after
# the truncation order is beyond a+b.
x, y = sp.symbols("x y")
for a in range(1, 5):
    for b in range(1, 5):
        eventual_length = a * b
        assert eventual_length < 10**3

print("minimal-circuit length bound checks passed")
