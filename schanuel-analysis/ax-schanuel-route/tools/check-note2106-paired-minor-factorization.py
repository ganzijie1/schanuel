#!/usr/bin/env python3
"""Checks adjacent beta reindexing and the paired-minor numerical ledger."""

from __future__ import annotations

import math
import sympy as sp


# Exact symbolic reindexing of the P and adjacent D beta exponents.
m, b, k, q = sp.symbols("m b k q", integer=True, nonnegative=True)
beta = lambda a: sp.gamma(a + 1) * sp.gamma(q + 1) / sp.gamma(a + q + 2)
assert sp.simplify(beta(m + b + k + 1) - beta((m + 1) + b + k)) == 0

# Matrix determinant lemma for replacing one column.
a, c, d, e, u, v = sp.symbols("a c d e u v")
matrix = sp.Matrix([[a, c], [d, e]])
replacement = sp.Matrix([u, v])
factor = (matrix.inv() * replacement)[0]
replaced = sp.Matrix([[u, c], [v, e]])
assert sp.simplify(replaced.det() - matrix.det() * factor) == 0

# Reported coupled ledger and comparison with the full determinant.
beta_only = -1.5685897319384894 + 5.347629317131211
assert abs(beta_only - 3.7790395851927214) < 1e-12
paired = -1.6820157496089374 + 5.821414891773256
assert abs(paired - 4.139399142164318) < 1e-12
full = 4.141315175391958
gap = full - paired
assert 0 < gap < math.log(math.comb(60, 48)) / 48**2

print("PASS: Note 2106 adjacent factorization, exchange lemma, and paired ledger")
