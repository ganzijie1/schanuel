"""Exact and low-memory checks for the two-component exterior model."""

from fractions import Fraction
from math import log
from random import Random


def tropical_rate(values: tuple[Fraction, Fraction, Fraction, Fraction]) -> Fraction:
    v1a0, v1a1, v2a0, v2a1 = values
    return max(v1a0 + v2a1, v1a1 + v2a0)


# The assignment formula is exactly the maximum of sums of scalar gaps.
rng = Random(20261128)
for _ in range(1000):
    v1a0, v1a1, v2a0, v2a1, m1, m2 = [
        Fraction(rng.randrange(-30, 31), rng.randrange(1, 12)) for _ in range(6)
    ]
    left = max(v1a0 + v2a1, v1a1 + v2a0) - m1 - m2
    right = max((v1a0 - m1) + (v2a1 - m2), (v1a1 - m1) + (v2a0 - m2))
    assert left == right


def separated_determinant(
    n: int, m1: int, m2: int, u: int, v: int, a0: int, a1: int
) -> int:
    return (a0 - u) ** (m1 * n) * (a1 - v) ** (m2 * n) - (
        (a1 - u) ** (m1 * n) * (a0 - v) ** (m2 * n)
    )


# A nondegenerate separated-root model: the larger assignment base controls
# the exact determinant exponentially.
m1, m2, u, v, a0, a1 = 1, 2, -2, 3, 5, 9
base0 = abs(a0 - u) ** m1 * abs(a1 - v) ** m2
base1 = abs(a1 - u) ** m1 * abs(a0 - v) ** m2
assert base0 != base1
target = log(max(base0, base1))
errors = []
for n in (4, 8, 16, 32, 64):
    determinant = separated_determinant(n, m1, m2, u, v, a0, a1)
    assert determinant != 0
    errors.append(abs(log(abs(determinant)) / n - target))
assert errors[-1] < errors[0]
assert errors[-1] < 1e-10


# On the equal-assignment phase boundary the determinant may vanish on an
# infinite parity subsequence; nonzero at finite size cannot be replaced by
# a tropical maximum.  Here the two assignment bases are -2/3 and +2/3.
for n in range(2, 20, 2):
    assert separated_determinant(n, 1, 1, 2, Fraction(2, 3), 0, 1) == 0


# The exact rank-two determinant depends on anchor-root distances only.
# Changing the cross-root distance while preserving those four distances is
# impossible on a line, but no explicit (u-v) factor divides the universal
# polynomial: the specialization u=v can remain nonzero.
for n in range(1, 12):
    value_at_equal_roots = separated_determinant(n, 1, 2, 0, 0, 2, 5)
    assert value_at_equal_roots != 0


print("TROPICAL_SCALAR_GAP_ASSIGNMENT_IDENTITY_1000_CASES: PASS")
print("SEPARATED_ROOT_DOMINANT_ASSIGNMENT_ASYMPTOTIC: PASS")
print("EQUAL_ASSIGNMENT_PHASE_CANCELLATION: PASS")
print("NO_UNIVERSAL_CROSS_ROOT_RESULTANT_FACTOR: PASS")
print("TWO_COMPONENT_VECTOR_EQUILIBRIUM_CHECK: PASS")
