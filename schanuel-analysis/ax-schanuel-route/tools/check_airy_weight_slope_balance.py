"""Exact rational ledger checks for Note 810."""

from fractions import Fraction


low = Fraction(1, 3)
high = Fraction(2, 3)
complex_weight = Fraction(1, 2)

assert low + high == 1
assert Fraction(1, 2) * low + Fraction(1, 2) * high == complex_weight

for N in range(1, 20):
    for M in range(1, 12):
        local_total = M * N * (low + high)
        global_det_weight = M * N
        assert local_total == global_det_weight

print("Airy weight-slope balance checks passed")
