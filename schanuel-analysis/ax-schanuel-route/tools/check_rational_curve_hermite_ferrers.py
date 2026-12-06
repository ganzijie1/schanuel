"""Exact checks of Note 807's confluent determinant and Airy tensor carrier."""

import itertools
import sympy as sp


def hermite_matrix(nodes, multiplicities):
    total = sum(multiplicities)
    rows = []
    for x, mult in zip(nodes, multiplicities):
        for r in range(mult):
            rows.append([
                sp.binomial(k, r) * x ** (k - r) if k >= r else 0
                for k in range(total)
            ])
    return sp.Matrix(rows)


tests = [
    ([0, 1], [1, 1]),
    ([-2, 1], [2, 1]),
    ([-3, 0, 2], [1, 2, 3]),
    ([1, 4, 9], [3, 1, 2]),
]

for nodes, multiplicities in tests:
    H = hermite_matrix(nodes, multiplicities)
    expected = sp.Integer(1)
    for i, j in itertools.combinations(range(len(nodes)), 2):
        expected *= (nodes[j] - nodes[i]) ** (
            multiplicities[i] * multiplicities[j]
        )
    assert sp.expand(H.det() - expected) == 0

    # Tensor determinant formula for a fixed full-rank two-channel block.
    K = sp.Matrix([[2, 3], [5, 11]])
    carrier = sp.kronecker_product(H, K)
    assert sp.expand(carrier.det() - H.det() ** 2 * K.det() ** H.rows) == 0

# For increasing real nodes, the canonical Hasse/degree ordering is positive.
H_pos = hermite_matrix([-4, -1, 3], [2, 3, 1])
assert H_pos.det() > 0

print("rational-curve Hermite Ferrers checks passed")
