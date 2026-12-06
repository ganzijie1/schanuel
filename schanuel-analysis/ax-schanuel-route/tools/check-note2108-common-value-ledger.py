#!/usr/bin/env python3
"""Checks all consistent common-nonzero-value dimension ledgers."""

for q in range(1, 9):
    for r in range(1, 5):
        intrinsic = (q - 1) - r - (q - 1)
        free_target = q - (r + 1) - (q - 1)
        old_target = q - r - q
        assert intrinsic == free_target == old_target == -r

# A divisor begins at -1 and needs two ideal external units to reach +1.
r = 1
base = -r
assert base + 1 == 0
assert base + 2 == 1

# A tautological average has only one independent difference conormal.
differences = ((1, -1), (-1, 1))
determinant = differences[0][0] * differences[1][1] \
    - differences[0][1] * differences[1][0]
assert determinant == 0

print("PASS: Note 2108 all common-value ledgers equal -r")
