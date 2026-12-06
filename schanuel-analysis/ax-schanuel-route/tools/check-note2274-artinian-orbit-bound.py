from math import comb
from artinian_tate_orbit_bound import (
    h_prime,
    lin_zero_dimensional_bound,
    omega_prime,
)


for m in range(1, 6):
    for d in range(1, 8):
        assert len(omega_prime(d, m)) == comb(m+d, d) - (m-1)

# In the top range, formula (2.2) of the paper is N-r.
for m in range(1, 6):
    for d in range(1, 8):
        N = comb(m+d, d)
        for r in range(max(m, N-3*d+2), N+1):
            assert lin_zero_dimensional_bound(m, d, r) == N-r

# Small hand-checkable cases.
assert lin_zero_dimensional_bound(2, 2, 2) == 4
assert lin_zero_dimensional_bound(2, 2, 3) == 3
assert lin_zero_dimensional_bound(2, 2, 6) == 0
assert h_prime(1, 3, 2) == 9

print("note2274 Artinian Tate-orbit thresholds verified")
