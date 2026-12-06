"""Check that a rank-two channel transition preserves the Plucker packet."""
from itertools import combinations
import sympy as sp


def minors_2(X):
    return {ij: sp.det(X.extract(ij, [0, 1])) for ij in combinations(range(X.rows), 2)}


# Generic right channel change: every 2-minor scales by det(W).
x = sp.symbols("x0:8")
X = sp.Matrix(4, 2, x)
a, b, c, d = sp.symbols("a b c d")
W = sp.Matrix([[a, b], [c, d]])
p = minors_2(X)
q = minors_2(X * W)
for ij in p:
    assert sp.factor(q[ij] - W.det() * p[ij]) == 0

# The Grassmann-Plucker relation is preserved (and is zero for every rank-two X).
plucker = p[(0, 1)] * p[(2, 3)] - p[(0, 2)] * p[(1, 3)] + p[(0, 3)] * p[(1, 2)]
assert sp.factor(plucker) == 0
plucker_q = q[(0, 1)] * q[(2, 3)] - q[(0, 2)] * q[(1, 3)] + q[(0, 3)] * q[(1, 2)]
assert sp.factor(plucker_q) == 0

# A concrete integral left basis change acts by the exterior-square matrix;
# it therefore preserves the same quadratic relation.
G = sp.Matrix([[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [1, 0, 0, 1]])
r = minors_2(G * X)
plucker_r = r[(0, 1)] * r[(2, 3)] - r[(0, 2)] * r[(1, 3)] + r[(0, 3)] * r[(1, 2)]
assert sp.factor(plucker_r) == 0

print("Plucker packet and syzygy are natural under channel transitions: passed")
