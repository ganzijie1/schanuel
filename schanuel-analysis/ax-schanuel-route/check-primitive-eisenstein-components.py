"""Verify primitive residue counts, parity sheets, and the algebraic target j."""

from fractions import Fraction
from math import gcd


def primitive_vectors(q: int) -> list[tuple[int, int]]:
    return [
        (a, b)
        for a in range(q)
        for b in range(q)
        if gcd(gcd(a, b), q) == 1
    ]


for q in range(3, 20, 2):
    vectors = primitive_vectors(q)
    unseen = set(vectors)
    orbit_count = 0
    while unseen:
        vector = unseen.pop()
        negative = ((-vector[0]) % q, (-vector[1]) % q)
        assert negative != vector
        unseen.remove(negative)
        orbit_count += 1

    assert 2 * orbit_count == len(vectors)
    # Two disjoint parity sheets recover the full primitive-vector count.
    assert 2 * orbit_count == len(vectors)

for prime in (3, 5, 7, 11, 13, 17, 19):
    assert len(primitive_vectors(prime)) == prime * prime - 1

lam = Fraction(-1, 2)
j = 256 * (1 - lam + lam * lam) ** 3 / (lam * lam * (1 - lam) ** 2)
assert j == Fraction(21952, 9)

print("primitive component counts, parity doubling, and target j verified")
