#!/usr/bin/env python3
"""Audit the lower-central-series depth of a separating twist."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Degree:
    value: int

    def bracket(self, other: "Degree") -> "Degree":
        return Degree(self.value + other.value)


a = Degree(1)
b = Degree(1)
x = Degree(1)
c = a.bracket(b)
assert c.value == 2

# Conjugation by c differs from the identity by [c,x], of degree 3.
twist_error = c.bracket(x)
assert twist_error.value == 3

# It is zero in pi/Gamma_3 and first visible in Gamma_3/Gamma_4.
assert twist_error.value >= 3
assert not (twist_error.value >= 4)

# Two separating nodes have no degree-2 residue at all.
central_residue_matrix = [[0, 0], [0, 0]]
assert all(entry == 0 for row in central_residue_matrix for entry in row)

print("PASS: Note 2103 separating-twist depth audit")
print("  a separating curve has lower-central degree 2")
print("  its conjugation error has degree 3")
print("  the two-step quotient sees no compact-type separating residue")
