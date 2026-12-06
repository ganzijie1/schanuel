"""Check the ideal-valued ordered-row selector in a DVR model."""
from itertools import combinations
import sympy as sp


p = 7
a, b = 3, 5
M = sp.Matrix([[p**a, 0, 0], [0, p**b, 0]])
entries = [abs(int(M[i, j])) for i in range(2) for j in range(3) if M[i, j]]
minors = [abs(int(M.extract([0, 1], cols).det())) for cols in combinations(range(3), 2)]
J = sp.gcd_list(entries)
D = sp.gcd_list(minors)
assert J == p**a
assert D == p**(a + b)
assert D // J == p**b

# Unimodular row/column changes do not change the two Fitting ideals.
U = sp.Matrix([[1, 1], [0, 1]])
V = sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
M2 = U * M * V
entries2 = [abs(int(M2[i, j])) for i in range(2) for j in range(3) if M2[i, j]]
minors2 = [abs(int(M2.extract([0, 1], cols).det())) for cols in combinations(range(3), 2)]
assert sp.gcd_list(entries2) == J
assert sp.gcd_list(minors2) == D

print("ideal-valued ordered-row selector retains the high DVR slope: passed")
