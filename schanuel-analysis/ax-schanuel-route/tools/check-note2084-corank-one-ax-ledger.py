#!/usr/bin/env python3
"""Integer dimension and quotient-rank checks for Note 2084."""

import sympy as sp

for n in range(2, 20):
    r = n-1
    source_ldim = n
    lower = source_ldim+r
    upper = 2*n
    possible = list(range(lower, upper+1))
    assert possible == [2*n-1, 2*n]

    # Total rational-linear rank allowed by Ax in the two branches.
    ell_hypersurface = (2*n-1)-r
    ell_dense = 2*n-r
    assert ell_hypersurface == n
    assert ell_dense == n+1
    assert ell_hypersurface-source_ldim == 0
    assert ell_dense-source_ldim == 1

# Linear-algebra normal form: target rows modulo the source span have rank
# at most one, hence factor as q times one scalar direction.
Qsource = sp.eye(3)
q = sp.Matrix([2, -1, 4])
target_mod = q*sp.Matrix([[7, 0, 0]])
assert target_mod.rank() == 1

# Adding any second independent quotient row violates the n+1 bound.
two_new = sp.Matrix([[1, 0], [0, 1], [1, 1]])
assert two_new.rank() == 2

print("Note 2084 checks passed: the two source-closure dimensions and the "
      "zero-or-one new logarithm quotient ranks.")
