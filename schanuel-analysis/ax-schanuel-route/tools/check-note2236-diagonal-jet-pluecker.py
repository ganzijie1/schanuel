from fractions import Fraction
from math import comb


def entry(center, lam, h):
    value = Fraction(1)
    for b, l, exponent in zip(center, lam, h):
        value *= b**exponent * comb(exponent, l)
    return value


centers = [
    (Fraction(3, 2), Fraction(5, 3)),
    (Fraction(3, 4), Fraction(5, 9)),
]
# Coordinate ratios are x=(1/2,1/3).
for lam0 in range(5):
    for lam1 in range(5):
        lam = (lam0, lam1)
        base = lam
        for i, x in enumerate((Fraction(1, 2), Fraction(1, 3))):
            adjacent = list(base)
            adjacent[i] += 1
            adjacent = tuple(adjacent)
            a00 = entry(centers[0], lam, base)
            a01 = entry(centers[0], lam, adjacent)
            a10 = entry(centers[1], lam, base)
            a11 = entry(centers[1], lam, adjacent)
            u = a00 * a11
            v = a01 * a10
            assert (u - v) / v == x - 1
            assert a00 == centers[0][0] ** lam0 * centers[0][1] ** lam1

print("note2236 diagonal jet slice and replicated Pluecker ratio verified")
