"""Finite regression example for the fixed-content lemma in Note 804."""

from fractions import Fraction


p = 7


def vp_integer(n: int) -> int:
    if n == 0:
        return 10**9
    n = abs(n)
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def vp(q: Fraction) -> int:
    return vp_integer(q.numerator) - vp_integer(q.denominator)


# A quotient Frobenius with two positive integral model slopes and a return
# row having a fixed denominator.  Scaling the quotient lattice by p^2 makes
# the row integral; the scaling is independent of N.
F = (p, p**2)
c = (Fraction(1, p**2), Fraction(3, p))
k = 2
c_integral = tuple(x * p**k for x in c)
assert min(vp(x) for x in c_integral) >= 0
assert any(x != 0 for x in c_integral)

previous_min = -1
for n in range(8):
    row = (
        c_integral[0] * F[0] ** n,
        c_integral[1] * F[1] ** n,
    )
    assert any(x != 0 for x in row)
    current_min = min(vp(x) for x in row if x != 0)
    assert current_min >= n
    assert current_min >= previous_min
    previous_min = current_min

print("fixed content slope checks passed")
