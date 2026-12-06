from fractions import Fraction
from math import comb
import sympy as sp


# Three centers separated by their first coordinate; q=0,1,2 is a frame.
centers = [
    (Fraction(2), Fraction(3)),
    (Fraction(3), Fraction(5)),
    (Fraction(5), Fraction(7)),
]
qs = [(0, 0), (1, 0), (2, 0)]
B = sp.Matrix([[sp.Rational((b[0] ** q[0] * b[1] ** q[1]).numerator,
                            (b[0] ** q[0] * b[1] ** q[1]).denominator)
                for q in qs] for b in centers])
assert B.det() != 0


def diagonal_block(lam):
    rows = []
    for b in centers:
        row = []
        for q in qs:
            value = b[0] ** (lam[0] + q[0]) * b[1] ** (lam[1] + q[1])
            value *= comb(lam[0] + q[0], lam[0]) * comb(lam[1] + q[1], lam[1])
            row.append(sp.Rational(value.numerator, value.denominator))
        rows.append(row)
    return sp.Matrix(rows)


for lam in ((0, 0), (3, 0), (0, 3), (3, 3), (6, 3)):
    block = diagonal_block(lam)
    assert block.det() != 0
    row_factor = sp.prod(
        sp.Rational((b[0] ** lam[0] * b[1] ** lam[1]).numerator,
                    (b[0] ** lam[0] * b[1] ** lam[1]).denominator)
        for b in centers
    )
    column_factor = sp.prod(
        comb(lam[0] + q[0], lam[0]) * comb(lam[1] + q[1], lam[1]) for q in qs
    )
    assert sp.expand(block.det() - row_factor * B.det() * column_factor) == 0

# R exceeds every coordinate of q plus one; retained lambdas cannot jump
# upward through lambda+q.
R = 4
retained = [(a, b) for a in range(0, 13, R) for b in range(0, 13, R)]
for lp in retained:
    for lam in retained:
        for q in qs:
            if all(lp[j] <= lam[j] + q[j] for j in range(2)):
                assert all(lp[j] <= lam[j] for j in range(2))

print("note2237 torus frame factorization and Ferrers residue triangularity verified")
