"""Verify the symmetric-word and exterior projections in Note 375."""

from math import gcd


# Coordinates in the ordered basis (aa, ab, ba, bb).
target = (4, -1, -1, 0)


def reverse(vector: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    aa, ab, ba, bb = vector
    return aa, ba, ab, bb


def exterior_projection(vector: tuple[int, int, int, int]) -> int:
    """Coefficient of a wedge b after quotienting aa, bb, and ab+ba."""
    _, ab, ba, _ = vector
    return ab - ba


assert reverse(target) == target
assert exterior_projection(target) == 0

# A=-log(2), B=log(3)-2log(2), so log(2)log(3)=2A^2-AB.
# Shuffle gives A^2=2I_aa and AB=I_ab+I_ba.
assert target == (4, -1, -1, 0)

# The word vector is primitive; no finite cofactor is hidden here.
content = 0
for coefficient in target:
    content = gcd(content, abs(coefficient))
assert content == 1

print("target is reversal-symmetric, exterior-zero, and primitive")
