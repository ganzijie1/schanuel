#!/usr/bin/env python3
"""Formal logarithmic-degree obstruction for confluent cross kernels."""

import itertools
import sympy as sp

a, b = sp.symbols("a b")  # log 2, log 3
vectors = [
    sp.Matrix([-1, 1]),   # Li_1(1/3)
    sp.Matrix([0, 1]),    # Li_1(2/3)
    sp.Matrix([1, -1]),   # Li_1(-1/2)
    sp.Matrix([1, 0]),    # Li_1(1/2)
]
log_r = [-b, a-b, -a, -a]


def det(x, y):
    return sp.det(sp.Matrix.hstack(x, y))


weight_vectors = []
for triple in itertools.combinations(range(4), 3):
    i, j, k = triple
    relation = {
        i: det(vectors[j], vectors[k]),
        j: det(vectors[k], vectors[i]),
        k: det(vectors[i], vectors[j]),
    }
    assert sum((relation[r]*vectors[r] for r in triple),
               sp.zeros(2, 1)) == sp.zeros(2, 1)
    weights = [sp.Integer(0)]*4
    for r in triple:
        weights[r] = sp.expand(
            relation[r]*sp.prod(log_r[s] for s in triple if s != r)
        )
        assert sp.Poly(weights[r], a, b).total_degree() in (0, 2)
    weight_vectors.append(weights)

expected = [
    [a**2-a*b, 0, a*b-b**2, 0],
    [a**2-a*b, a*b, 0, a*b-b**2],
    [a**2, 0, a*b, 0],
    [0, a**2, -a**2+a*b, a**2-a*b],
]
assert all(
    all(sp.expand(actual-entry) == 0
        for actual, entry in zip(row, expected_row))
    for row, expected_row in zip(weight_vectors, expected)
)


# No rational constant combination of the four confluent triples gives the
# target nontrivial dilogarithm weights.
coefficients = sp.symbols("c0:4")
target = [1, -1, 2, -2]
equations = []
for sheet in range(4):
    expression = sp.expand(sum(coefficients[t]*weight_vectors[t][sheet]
                               for t in range(4))-target[sheet])
    equations.extend(sp.Poly(expression, a, b).coeffs())
assert sp.solve(equations, coefficients, dict=True) == []

print("note2314 confluent cross-kernel logarithmic-degree obstruction verified")
