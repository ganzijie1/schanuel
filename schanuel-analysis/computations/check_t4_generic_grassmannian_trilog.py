#!/usr/bin/env python3
"""Exact checks for the generic Grassmannian trilogarithm owner audit."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


CONFIGS = {
    "A": [
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
        (1, -6, -6),
        (1, -4, -3),
        (1, 2, 3),
    ],
    "B": [
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
        (1, -6, -6),
        (1, -4, -2),
        (1, -2, -4),
    ],
}


def det3(a, b, c):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def parity(p):
    inversions = sum(
        p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))
    )
    return -1 if inversions % 2 else 1


def triple_ratio(points, p):
    def delta(i, j, k):
        return det3(points[i], points[j], points[k])

    a, b, c, d, e, f = p
    return Fraction(
        delta(a, b, d) * delta(b, c, e) * delta(c, a, f),
        delta(a, b, e) * delta(b, c, f) * delta(c, a, d),
    )


def alternating_cycle(points):
    result = Counter()
    for p in permutations(range(6)):
        result[triple_ratio(points, p)] += parity(p)
    return {r: coefficient for r, coefficient in result.items() if coefficient}


def valuation_vector(q, primes):
    numerator = sp.factorint(abs(q.numerator))
    denominator = sp.factorint(q.denominator)
    assert set(numerator) | set(denominator) <= set(primes)
    return [numerator.get(p, 0) - denominator.get(p, 0) for p in primes]


def iterated_boundary(cycle, coefficient_content):
    primes = sorted(
        {
            p
            for r in cycle
            for q in (r, 1 - r)
            for p in (
                set(sp.factorint(abs(q.numerator)))
                | set(sp.factorint(q.denominator))
            )
        }
    )
    wedge_pairs = list(combinations(range(len(primes)), 2))
    tensor = sp.zeros(len(wedge_pairs), len(primes))
    for r, coefficient in cycle.items():
        r_vector = valuation_vector(r, primes)
        one_minus_r_vector = valuation_vector(1 - r, primes)
        for row, (i, j) in enumerate(wedge_pairs):
            wedge = (
                one_minus_r_vector[i] * r_vector[j]
                - one_minus_r_vector[j] * r_vector[i]
            )
            for column in range(len(primes)):
                tensor[row, column] += coefficient * wedge * r_vector[column]
    primitive_tensor = tensor.applyfunc(lambda value: value // coefficient_content)
    return primes, wedge_pairs, primitive_tensor


def log_minor(n, x, y):
    factors = sp.factorint(abs(n))
    assert set(factors) <= {2, 3}
    return factors.get(2, 0) * x + factors.get(3, 0) * y


def cubic_correction(points, x, y):
    def delta(i, j, k):
        return det3(points[i], points[j], points[k])

    total = 0
    for p in permutations(range(6)):
        total += parity(p) * (
            log_minor(delta(p[0], p[1], p[2]), x, y)
            * log_minor(delta(p[1], p[2], p[3]), x, y)
            * log_minor(delta(p[2], p[3], p[4]), x, y)
        )
    return sp.factor(total / 9)


def main():
    expected_minor_sets = {
        "A": {1, 2, 3, 4, 6, 8, 9},
        "B": {1, 2, 4, 6, 12},
    }
    expected_terms = {"A": 28, "B": 16}
    expected_contents = {"A": 6, "B": 12}
    expected_rows = {"A": sp.Matrix([[-150, -90]]), "B": sp.Matrix([[-30, 30]])}

    cycles = {}
    for name, points in CONFIGS.items():
        minors = [
            det3(points[i], points[j], points[k])
            for i, j, k in combinations(range(6), 3)
        ]
        assert all(minors)
        assert {abs(value) for value in minors} == expected_minor_sets[name]

        cycle = alternating_cycle(points)
        cycles[name] = cycle
        assert len(cycle) == expected_terms[name]
        content = gcd(*[abs(value) for value in cycle.values()])
        assert content == expected_contents[name]

        primes, wedge_pairs, tensor = iterated_boundary(cycle, content)
        assert tensor.rank() == 1
        row_23 = wedge_pairs.index((primes.index(2), primes.index(3)))
        assert tensor[row_23, :2] == expected_rows[name]
        for row in range(tensor.rows):
            if row != row_23:
                assert tensor[row, :] == sp.zeros(1, tensor.cols)
        assert tensor[:, 2:] == sp.zeros(tensor.rows, tensor.cols - 2)

        smith = smith_normal_form(tensor, domain=ZZ)
        nonzero_smith = [abs(smith[i, i]) for i in range(min(smith.shape)) if smith[i, i]]
        assert nonzero_smith == [30]

    # Favorable saturation removes the common Smith content 30.
    attachment = sp.Matrix([[5, 3], [1, -1]])
    assert attachment.det() == -8
    assert smith_normal_form(attachment, domain=ZZ) == sp.diag(1, 8)
    gram = attachment.T * attachment
    assert gram == sp.Matrix([[26, 14], [14, 10]])
    eigenvalues = set(gram.eigenvals())
    lambda_minus = 18 - 2 * sp.sqrt(65)
    lambda_plus = 18 + 2 * sp.sqrt(65)
    assert eigenvalues == {lambda_minus, lambda_plus}
    assert sp.N(lambda_minus) > 0
    assert sp.N(lambda_minus / lambda_plus) < 1
    assert sp.N((1 + lambda_minus) / (1 + lambda_plus)) < 1

    # The decomposable log-cubic correction in Goncharov--Zhao, Theorem 1.3.
    x, y = sp.symbols("X Y", positive=True, real=True)
    a, b = sp.symbols("a b", real=True)
    correction_a = cubic_correction(CONFIGS["A"], x, y)
    correction_b = cubic_correction(CONFIGS["B"], x, y)
    assert correction_a == -sp.Rational(2, 3) * x * y * (5 * x - 3 * y)
    assert correction_b == -sp.Rational(4, 3) * x**2 * y

    hessian_a = sp.hessian(correction_a, (x, y))
    hessian_b = sp.hessian(correction_b, (x, y))
    assert sp.simplify(
        hessian_a.det()
        + sp.Rational(16, 9) * (25 * x**2 - 15 * x * y + 9 * y**2)
    ) == 0
    assert sp.simplify(hessian_b.det() + sp.Rational(64, 9) * x**2) == 0

    combined_hessian = sp.hessian(a * correction_a + b * correction_b, (x, y))
    positive_quadratic = (
        25 * x**2 * a**2
        + 20 * x**2 * a * b
        + 4 * x**2 * b**2
        - 15 * x * y * a**2
        - 6 * x * y * a * b
        + 9 * y**2 * a**2
    )
    assert sp.simplify(
        combined_hessian.det() + sp.Rational(16, 9) * positive_quadratic
    ) == 0
    assert sp.factor(sp.discriminant(positive_quadratic, b)) == -108 * x**2 * y**2 * a**2

    print("PASS: both six-point configurations are generic and 2,3-Plucker supported")
    print("PASS: primitive alternating cycles have coefficient contents 6 and 12")
    print("PASS: full iterated boundaries cancel all added-prime rows")
    print("PASS: favorable saturated attachment has Smith type (1,8)")
    print("PASS: Gram eigenvalues are 18 +/- 2*sqrt(65), with same-owner ratio < 1")
    print("PASS: every nonzero correction-Hessian combination is indefinite")
    print("T4_GENERIC_GRASSMANNIAN_TRILOG=PASS")


if __name__ == "__main__":
    main()
