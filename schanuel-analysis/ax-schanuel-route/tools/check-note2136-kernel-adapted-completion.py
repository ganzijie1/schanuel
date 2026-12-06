#!/usr/bin/env python3
"""Exact linear-algebra checks for Note 2136's adapted completion."""

from __future__ import annotations

import sympy as sp


# A surjective 4-row map with a prescribed two-row Ferrers block.
e = sp.symbols("e", nonzero=True)
A = sp.Matrix([
    [e, 0, 1, 2, 0, 1],
    [3, e, 2, 1, 1, 0],
    [1, 4, 0, 2, 3, 1],
    [2, 1, 3, 0, 1, 5],
])
assert A.rank() == 4

top = A[:2, :]
kernel = top.nullspace()
assert len(kernel) == 4
K = sp.Matrix.hstack(*kernel)
assert (top * K).applyfunc(sp.simplify) == sp.zeros(2, 4)

# The lower map on the top-row kernel is surjective.
lower_on_kernel = A[2:, :] * K
assert lower_on_kernel.rank() == 2
pivots = lower_on_kernel.rref()[1]
chosen_kernel = K[:, list(pivots)]

# Prescribed first two ambient columns give B; chosen kernel columns give
# the zero top-right block and a nonsingular lower-right block.
prescribed = sp.eye(6)[:, :2]
columns = prescribed.row_join(chosen_kernel)
adapted = A * columns
B = adapted[:2, :2]
D = adapted[2:, 2:]
assert adapted[:2, 2:].applyfunc(sp.simplify) == sp.zeros(2, 2)
assert sp.factor(adapted.det() - B.det() * D.det()) == 0
assert sp.factor(B.det() - e**2) == 0
assert D.det() != 0

# Reversing only the two prescribed columns changes the sign exactly once.
reversed_columns = columns[:, [1, 0, 2, 3]]
assert sp.factor((A * reversed_columns).det() + adapted.det()) == 0

print("PASS: Note 2136 kernel-adapted block factorization")
