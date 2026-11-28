"""Exact regression certificate for the T2--T4 Schur/content identity.

The mathematical proof is in T2-T4-SCHUR-COMPLEMENT-BRIDGE.md.  This script
guards the orientation of the saturation indices and the square in the
leverage formula on several full-row-rank integer examples.
"""

from itertools import combinations
from math import gcd

import sympy as sp


def maximal_minors(matrix):
    rank = matrix.rows
    return [
        sp.det(matrix[:, columns])
        for columns in combinations(range(matrix.cols), rank)
    ]


def determinantal_content(matrix):
    result = 0
    for minor in maximal_minors(matrix):
        result = gcd(result, abs(int(minor)))
    return sp.Integer(result)


def audit(matrix):
    matrix = sp.Matrix(matrix)
    assert matrix.rank() == matrix.rows
    lower = matrix[:-1, :]
    assert lower.rank() == lower.rows

    gram = matrix * matrix.T
    lower_gram = lower * lower.T
    target = sp.zeros(matrix.rows, 1)
    target[-1] = 1
    leverage = (target.T * gram.inv() * target)[0]

    delta = determinantal_content(matrix)
    lower_delta = determinantal_content(lower)
    quotient_covol_sq = sp.factor(
        (sp.det(lower_gram) / lower_delta**2)
        / (sp.det(gram) / delta**2)
    )
    schur_content_sq = sp.factor((delta / lower_delta) ** 2 * leverage)

    assert quotient_covol_sq == schur_content_sq
    assert sp.factor(sp.det(gram) * leverage - sp.det(lower_gram)) == 0
    return {
        "shape": matrix.shape,
        "delta_A": delta,
        "delta_B": lower_delta,
        "leverage": leverage,
        "quotient_covol_sq": quotient_covol_sq,
    }


def main():
    examples = (
        [[1, 0, 1], [0, 2, 1]],
        [[2, 0, 0, 2], [0, 3, 0, 3], [1, 1, 2, 0]],
        [[1, 2, 0, 1, 0], [0, 2, 3, 0, 1], [2, 0, 1, 1, 1]],
    )
    print([audit(example) for example in examples])


if __name__ == "__main__":
    main()
