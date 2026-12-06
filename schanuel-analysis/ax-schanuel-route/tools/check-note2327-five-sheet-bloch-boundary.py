#!/usr/bin/env python3
"""Check that the non-cusp five-sheet element has zero Bloch boundary."""

from collections import defaultdict

# Exponent vectors in the ordered basis (-1, 2, 3) of Q^x.
vectors = {
    "1/3": (0, 0, -1),
    "2/3": (0, 1, -1),
    "-1/2": (1, -1, 0),
    "1/2": (0, -1, 0),
}
one_minus = {
    "1/3": (0, 1, -1),
    "2/3": (0, 0, -1),
    "-1/2": (0, -1, 1),
    "1/2": (0, -1, 0),
}
weights = {"1/3": 1, "2/3": -1, "-1/2": 2, "1/2": -2}


def wedge(left, right):
    result = {}
    for i in range(3):
        for j in range(i+1, 3):
            result[i, j] = left[i]*right[j]-left[j]*right[i]
    return result


boundary = defaultdict(int)
for sheet, weight in weights.items():
    for pair, coefficient in wedge(vectors[sheet], one_minus[sheet]).items():
        boundary[pair] += weight*coefficient

# The 2 wedge 3 component vanishes integrally.  Components involving -1
# are even, hence vanish because -1 has order two in Q^x.
assert boundary[1, 2] == 0
assert boundary[0, 1] % 2 == 0
assert boundary[0, 2] % 2 == 0
assert boundary == {(0, 1): -2, (0, 2): 2, (1, 2): 0}

print("note2327 five-sheet non-cusp element has zero Bloch boundary")

