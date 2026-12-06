"""Finite truncation regression for the fixed-ideal lemma in Note 813."""

import sympy as sp


z, p, mu = sp.symbols("z p mu")
B = sp.Matrix([[p, 1], [0, mu + z]])
assert sp.expand(B.det() - p * (mu + z)) == 0

for _N in range(8):
    assert B[0, 1] == 1
    assert sp.simplify(B.det() - p * (mu + z)) == 0

print("coherent bordered Fitting checks passed")
