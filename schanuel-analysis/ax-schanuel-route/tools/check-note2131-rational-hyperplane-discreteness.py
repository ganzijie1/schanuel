#!/usr/bin/env python3
"""Exact checks for Note 2131's lattice-discreteness obstruction."""

from __future__ import annotations

from fractions import Fraction


# A rational normal, cleared to an integral primitive normal.
f = [Fraction(2, 3), Fraction(-5, 6), Fraction(7, 4)]
A = 12
normal = [int(A * value) for value in f]
assert normal == [8, -10, 21]

# Any nonzero residual on a q-denominator lattice is at least 1/(Aq).
for q in range(1, 40):
    for m0 in range(-4, 5):
        for m1 in range(-4, 5):
            for m2 in range(-4, 5):
                integer_residual = normal[0] * m0 + normal[1] * m1 + normal[2] * m2
                residual = sum(fj * Fraction(mj, q)
                               for fj, mj in zip(f, (m0, m1, m2)))
                assert residual == Fraction(integer_residual, A * q)
                if residual:
                    assert abs(residual) >= Fraction(1, A * q)

# If the cleared residual has absolute value below one, integrality forces zero.
for integer_residual in range(-10, 11):
    if abs(integer_residual) < 1:
        assert integer_residual == 0

print("PASS: Note 2131 rational-hyperplane lattice discreteness")
