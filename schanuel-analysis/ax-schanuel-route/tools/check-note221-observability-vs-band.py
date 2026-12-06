"""Show that edge observability plus interval support does not imply a Jacobi band.

The matrix is exactly the L=2 Taylor-basis matrix from note 147, formula
(2.1).  The one-dimensional endpoint interval U=<1> embeds injectively in
the edge coefficient space, but J_L U is not contained in U.  Therefore U
cannot be a primary spectral band.  A genuine intertwiner/invariance proof
is an additional hypothesis.
"""

from fractions import Fraction


def mat_vec(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def proportional(u, v):
    pivot = next((i for i, x in enumerate(u) if x), None)
    if pivot is None:
        return all(x == 0 for x in v)
    ratio = Fraction(v[pivot], u[pivot])
    return all(Fraction(y) == ratio * x for x, y in zip(u, v))


# Columns are J_L(t^h), h=0,1,2, in the basis (1,t,t^2).
J2 = [
    [4, -2, 0],
    [2, 1, -4],
    [0, 1, -2],
]

# This is an initial endpoint interval in the coordinate flag.
u = [1, 0, 0]
Ju = mat_vec(J2, u)

assert u != [0, 0, 0]  # the edge observation map can be the identity
assert Ju == [4, 2, 0]
assert not proportional(u, Ju)

print("endpoint interval U=<1> is observed injectively")
print(f"J_2(1) has Taylor coordinates {Ju}")
print("U is not J_2-invariant, hence is not a consecutive primary band")
print("PASS: an explicit filtered intertwiner is logically necessary")
