"""Exact Plucker/primitivity audit for a three-channel Airy Smith frame."""
import sympy as sp
from itertools import combinations


pi = sp.symbols("pi")
a, b = sp.symbols("a b", integer=True, nonnegative=True)

B = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
D = sp.diag(1, pi**a, pi**b)
M = D * B

minors = {}
for rows in combinations(range(3), 2):
    for cols in combinations(range(3), 2):
        minors[(rows, cols)] = sp.factor(M.extract(rows, cols).det())

assert sp.simplify(minors[((0, 1), (0, 1))] / pi**a) == 1
assert sp.simplify(minors[((0, 2), (0, 2))] / pi**b) == 1
assert sp.simplify(minors[((1, 2), (1, 2))] / pi**(a + b)) == 1

assert B.det() == 1
adj = B.adjugate()
assert sp.gcd_list([int(adj[i, j]) for i in range(3) for j in range(3)]) == 1

print("primitive Plucker coordinates and Airy Smith slopes: passed")
