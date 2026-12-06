from fractions import Fraction
from itertools import product
from math import comb, log

import sympy as sp


t = sp.symbols("t")


def truncated_log(L):
    return sum(sp.Rational((-1) ** (r + 1), r) * t**r for r in range(1, L + 1))


def determinant_for_shape(shape, L, a, b):
    G = truncated_log(L)
    ordered = sorted(shape, key=lambda ij: ij[0] * L + ij[1])
    degrees = [i * L + j for i, j in ordered]
    assert len(set(degrees)) == len(degrees)
    columns = [sp.expand((a + G) ** i * b**j * (1 + t) ** j) for i, j in ordered]
    M = sp.Matrix(
        len(ordered),
        len(ordered),
        lambda r, c: columns[c].coeff(t, degrees[r]),
    )
    I = sum(i for i, _ in ordered)
    J = sum(j for _, j in ordered)
    g = sp.Rational((-1) ** (L + 1), L)
    return sp.factor(M.det()), sp.factor(g**I * b**J), I, J


def audit():
    shapes = []
    for D in range(1, 5):
        shapes.append([(i, j) for i in range(D + 1) for j in range(D + 1 - i)])
        shapes.append([(i, j) for i in range(D + 1) for j in range((i % 2) + 1)])
    shapes.append([(0, 0), (1, 3), (2, 1), (3, 4)])

    cases = 0
    for shape in shapes:
        width = max(j for _, j in shape) - min(j for _, j in shape)
        L = width + 2
        for a, b in ((0, 2), (3, 5), (-2, 7)):
            det, target, _, _ = determinant_for_shape(shape, L, a, b)
            assert sp.expand(det - target) == 0
            cases += 1

    for D in range(1, 9):
        shape = [(i, j) for i in range(D + 1) for j in range(D + 1 - i)]
        _, _, I, J = determinant_for_shape(shape, D + 1, 2, 3)
        assert len(shape) == comb(D + 2, 2)
        assert I == J == comb(D + 2, 3)

    ratios = []
    for D in (20, 50, 100, 200):
        cost = comb(D + 2, 3) * log(D + 1)
        ratios.append(cost / (D**3 * log(D)))
    assert abs(ratios[-1] - Fraction(1, 6)) < 0.01
    print({"shape_cases": cases, "asymptotic_ratios": ratios})
    print("PASS: mixed-radix Ferrers minors have exact fixed-character determinant and sign")


if __name__ == "__main__":
    audit()

