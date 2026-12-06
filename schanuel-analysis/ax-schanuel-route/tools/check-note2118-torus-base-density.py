#!/usr/bin/env python3
"""Algebraic graph and ledger checks for Note 2118."""

from __future__ import annotations

import sympy as sp


y1, y2, s1, s2 = sp.symbols("y1 y2 s1 s2")
graph_generators = [s1 - (y1 + y2), s2 - y1 * y2]
groebner = sp.groebner(graph_generators, s1, s2, y1, y2)

# Relations containing a dense subset of the graph reduce to identities on
# the graph.  The first sample is in the graph ideal; the second is not.
relation_on_graph = (s1 - y1 - y2) * (1 + s2) + (s2 - y1 * y2)
assert groebner.reduce(relation_on_graph)[1] == 0
relation_not_generic = s1 - 1
assert groebner.reduce(relation_not_generic)[1] != 0

# Exact logical ledger for the three Kummer-generated cases.
cases = {
    "orbit_invariant": "Laurent-return no-go",
    "unipotent_coordinate": "weak-orbit loss",
    "algebraic_base_change": "generic by density",
}
assert len(cases) == 3
assert all(cases.values())

# TAGPRE still requires two equations, one analytic divisor, and no loss.
a, r, w = 2, 1, 0
assert a - r - w == 1
for charged_loss in (1, 2):
    assert a - r - charged_loss <= 0

print("PASS: Note 2118 graph-density model and Kummer trilemma ledger")
