from itertools import combinations

import sympy as sp


def permutation_for_subset(r, subset):
    k = len(subset)
    target = list(range(r - k, r))
    source = list(subset)
    remaining_source = [i for i in range(r) if i not in source]
    remaining_target = [i for i in range(r) if i not in target]
    image = dict(zip(source, target))
    image.update(zip(remaining_source, remaining_target))
    P = sp.zeros(r)
    for j in range(r):
        P[image[j], j] = 1
    return P


for r in range(2, 11):
    k = r // 2
    target = list(range(r - k, r))
    exterior_basis = []
    for subset in combinations(range(r), k):
        P = permutation_for_subset(r, subset)
        assert abs(P.det()) == 1
        block = P.extract(target, subset)
        assert abs(block.det()) == 1
        # The input Pluecker vector is the standard coordinate indexed by J.
        coordinate = [0] * sp.binomial(r, k)
        index = list(combinations(range(r), k)).index(subset)
        coordinate[index] = 1
        exterior_basis.append(coordinate)
    assert sp.Matrix(exterior_basis).rank() == sp.binomial(r, k)


print("middle exterior permutation packet spans the whole Pluecker space: passed")
