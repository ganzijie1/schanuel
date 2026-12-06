#!/usr/bin/env python3
"""Checks for Note 2217's uniform exterior transfer and beta packing."""

from itertools import combinations, product
from math import comb, e

import numpy as np


# Exact Cauchy--Binet identity and the Euclidean exterior-norm inequality.
A = np.array([[1, 2, -1, 3], [0, 1, 2, -2]], dtype=float)
T = np.array([[1, 0, 2], [0, 1, -1], [1, 1, 0], [2, -1, 1]], dtype=float)
AT = A @ T


def minors(matrix, size):
    return np.array([np.linalg.det(matrix[:, columns])
                     for columns in combinations(range(matrix.shape[1]), size)])


wedge_A = minors(A, 2)
wedge_AT = minors(AT, 2)
wedge_T = np.array([np.linalg.det(T[np.array(rows)[:, None], columns])
                    for rows in combinations(range(T.shape[0]), 2)
                    for columns in combinations(range(T.shape[1]), 2)])
assert np.linalg.norm(wedge_AT) <= np.linalg.norm(wedge_A)*np.linalg.norm(wedge_T) + 1e-9
assert max(abs(wedge_A)) <= np.linalg.norm(wedge_A)


def simplex_points(H, weights):
    bounds = [H//weight for weight in weights]
    return [alpha for alpha in product(*[range(bound + 1) for bound in bounds])
            if sum(weights[i]*alpha[i] for i in range(len(weights))) <= H]


# Exact disjoint packet count along the first coordinate.
for D, H, w, m in ((3, 30, 2, 4), (4, 24, 1, 3)):
    weights = [w] + [i + 1 for i in range(1, D)]
    transverse_weights = weights[1:]
    transverse = simplex_points(H - 2*w*m, transverse_weights)
    packets = []
    for alpha in transverse:
        packet = [(j,) + alpha for j in range(2*m)]
        assert all(sum(weights[i]*point[i] for i in range(D)) <= H
                   for point in packet)
        packets.append(set(packet))
    for i in range(len(packets)):
        for j in range(i):
            assert packets[i].isdisjoint(packets[j])


eta = 0.14010786762913624
for D in range(2, 40):
    c = 1/(D + 1)
    gain = eta*D*c*c*(1 - 2*c)**(D - 1)
    asymptotic = eta/(e*e*D)
    assert gain > 0
    if D >= 20:
        assert 0.7 < gain/asymptotic < 1.4
    # Numerical derivative changes sign around the exact optimizer.
    left = c*(1 - 1e-4)
    right = c*(1 + 1e-4)
    objective = lambda x: x*x*(1 - 2*x)**(D - 1)
    assert objective(c) >= objective(left)
    assert objective(c) >= objective(right)

print("note2217 exterior transfer, disjoint packing, and gain constants verified")

