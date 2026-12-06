#!/usr/bin/env python3
"""Exact finite audits for Note 1696's ordered Muenz-column route."""

from fractions import Fraction
from itertools import combinations

import sympy as sp


def inversion_parity(order):
    return sum(order[i] > order[j] for i in range(len(order))
               for j in range(i + 1, len(order))) % 2


def check_muntz_remainder():
    y = sp.symbols("y")
    nodes = [sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4)]
    beta = [0, 1, 3, 4]
    base = sp.Matrix([[s**b for b in beta[:-1]] for s in nodes]).det()
    augmented = sp.Matrix([[s**b for b in beta] for s in nodes] +
                          [[y**b for b in beta]]).det()
    F = sp.Poly(sp.cancel(augmented / base), y)
    assert F.degree() == beta[-1]
    assert F.LC() == 1
    assert all(F.eval(s) == 0 for s in nodes)

    # Arithmetic-progression frequencies reduce to an ordinary Vandermonde
    # in y^delta, giving an exact factorization.
    delta = 2
    beta_ap = [delta * j for j in range(4)]
    base_ap = sp.Matrix([[s**b for b in beta_ap[:-1]]
                         for s in nodes]).det()
    aug_ap = sp.Matrix([[s**b for b in beta_ap] for s in nodes] +
                       [[y**b for b in beta_ap]]).det()
    F_ap = sp.factor(sp.cancel(aug_ap / base_ap))
    assert sp.expand(F_ap - sp.prod(y**delta - s**delta for s in nodes)) == 0


def check_highest_frequency_extraction():
    """The Euler-operator product kills every old frequency exactly."""
    y = sp.symbols("y", positive=True)
    beta = [0, 2, 5, 7]
    gamma = 11
    coefficients = [sp.Rational(2, 3), -4, sp.Rational(7, 5), 9]
    remainder = y**gamma + sum(c * y**b for c, b in zip(coefficients, beta))

    def euler(polynomial):
        return sp.expand(y * sp.diff(polynomial, y))

    extracted = remainder
    for b in beta:
        extracted = sp.expand(euler(extracted) - b * extracted)
    expected = sp.prod(gamma - b for b in beta) * y**gamma
    assert sp.expand(extracted - expected) == 0


def check_cauchy_mobius_factor():
    x, y, z = sp.symbols("x y z", positive=True)
    r = sp.symbols("r0:4", positive=True)
    s = [x * ri / (1 - ri) for ri in r]
    y_of_z = x * z / (1 - z)
    product = sp.prod((y_of_z - si) / (x + si) for si in s)
    target = sp.prod(z - ri for ri in r) / (1 - z)**len(r)
    assert sp.factor(product - target) == 0


def check_separate_sublevel_bound():
    # Outside radius eta/d around every real root, the monic product is at
    # least (eta/d)^d.  The removed intervals have total length <= 2 eta.
    roots = [Fraction(1, 10), Fraction(2, 10), Fraction(1, 2),
             Fraction(7, 10), Fraction(9, 10)]
    d = len(roots)
    eta = Fraction(1, 20)
    radius = eta / d
    removed_length_upper_bound = 2 * d * radius
    assert removed_length_upper_bound == 2 * eta
    test_points = [Fraction(k, 200) for k in range(1, 200)
                   if all(abs(Fraction(k, 200) - root) >= radius
                          for root in roots)]
    threshold = radius**d
    for point in test_points:
        value = abs(sp.prod(point - root for root in roots))
        assert value >= threshold


def check_product_system_dimension():
    # After z=y/(x+y), Q(z)F(z) naively contains
    # z^(beta_j+k)(1-z)^(-beta_j).  Frequencies with distinct fractional
    # parts make all (d+1)^2 functions independent: different j have
    # different Puiseux classes, and fixed-j monomials have different k.
    for d in range(1, 9):
        beta = [Fraction(j + 1, d + 2) for j in range(d + 1)]
        labels = [(beta[j] + k, beta[j]) for j in range(d + 1)
                  for k in range(d + 1)]
        assert len(labels) == (d + 1)**2
        assert len(set(labels)) == (d + 1)**2
        for j1, j2 in combinations(range(d + 1), 2):
            assert (beta[j1] - beta[j2]).denominator != 1


def check_gap_and_shift_obstructions():
    # d=1: F=y^epsilon-s^epsilon.  An exponentially small epsilon forces an
    # exponentially small remainder on every fixed compact interval.
    s, y = sp.Rational(1, 2), sp.Rational(3, 4)
    for denominator in (10, 100, 1000):
        epsilon = sp.Rational(1, denominator)
        value = float(y**epsilon - s**epsilon)
        assert 0 < value < 1 / denominator

    # Consecutive frequencies shifted by H give F=y^H(y-s), so a large
    # common frequency shift costs H on an interval below one.
    Y = sp.symbols("Y")
    for H in (1, 3, 8):
        matrix = sp.Matrix([[s**H, s**(H + 1)],
                            [Y**H, Y**(H + 1)]])
        F = sp.cancel(matrix.det() / s**H)
        assert sp.expand(F - Y**H * (Y - s)) == 0


def check_global_sort_and_nested_bases():
    # A fixed global beta order restricts coherently to every nested set.
    beta = [0, 1, 2, 3, 4, 5]
    nodes = [1, 2, 3, 4]
    matrix = sp.Matrix([[sp.Integer(x)**b for b in beta] for x in nodes])
    base = [0, 3]
    extras = [1, 4]
    nested = [base, base + extras[:1], base + extras]
    assert all(set(nested[k]).issubset(nested[k + 1])
               for k in range(len(nested) - 1))

    for indices in nested:
        rows = list(range(len(indices)))
        block_det = matrix.extract(rows, indices).det()
        sorted_indices = sorted(indices, key=lambda j: beta[j])
        sorted_det = matrix.extract(rows, sorted_indices).det()
        permutation = [sorted_indices.index(j) for j in indices]
        assert block_det == (-1)**inversion_parity(permutation) * sorted_det
        assert sorted_det > 0

    # Desnanot--Jacobi, hence Bareiss exact division, is independent of
    # whether the nested columns were originally contiguous.
    M = matrix.extract(range(4), sorted(base + extras))
    lhs = M.det() * M.extract([0, 1], [0, 1]).det()
    rhs = (M.extract([0, 1, 2], [0, 1, 2]).det() *
           M.extract([0, 1, 3], [0, 1, 3]).det() -
           M.extract([0, 1, 2], [0, 1, 3]).det() *
           M.extract([0, 1, 3], [0, 1, 2]).det())
    assert lhs == rhs


def main():
    check_muntz_remainder()
    check_highest_frequency_extraction()
    check_cauchy_mobius_factor()
    check_separate_sublevel_bound()
    check_product_system_dimension()
    check_gap_and_shift_obstructions()
    check_global_sort_and_nested_bases()
    print("ordered Muenz-column insertion audit: PASS")


if __name__ == "__main__":
    main()
