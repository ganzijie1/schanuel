#!/usr/bin/env python3
"""Exact simplex-age certificate for the interior six-term Hodge owner."""

from fractions import Fraction


order = 7
weights = (1, 1, 1, 4)

ages = []
residue_vectors = []
for k in range(order):
    residues = tuple((k * w) % order for w in weights)
    age = Fraction(sum(residues), order)
    assert age.denominator == 1
    ages.append(int(age))
    residue_vectors.append(residues)

assert ages == [0, 1, 1, 2, 2, 3, 3]
hstar = tuple(ages.count(j) for j in range(4))
assert hstar == (1, 2, 2, 2)

interior_classes = tuple(k for k in range(1, order)
                         if ages[k] == 1 and all(residue_vectors[k]))
assert interior_classes == (1, 2)
assert residue_vectors[1] == (1, 1, 1, 4)
assert residue_vectors[2] == (2, 2, 2, 1)

# The exact circuit comparison from the selected support.
C = ((-2, 1), (1, 3))
det_C = C[0][0] * C[1][1] - C[0][1] * C[1][0]
assert det_C == -7

print({
    "simplex_order": order,
    "age_spectrum": ages,
    "hstar": hstar,
    "interior_classes": interior_classes,
    "interior_barycentric_numerators": [residue_vectors[k] for k in interior_classes],
    "toric_h20_rank": len(interior_classes),
    "circuit_comparison_index": abs(det_C),
    "rank2_rational_flat_subsystem": "NOT_PROVED",
    "integral_primitive_h2_owner": "CANDIDATE",
    "all_place_return": "OPEN",
    "schanuel_proved": False,
    "status": "INTERIOR_SIXTERM_TORIC_HODGE_OWNER_PASS",
})
