"""Verify the full-rank F-adic flag produced by the three-theta cycle."""

import importlib.util
from math import comb, prod

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)

Q = [-2, 3, 3, -2]


def multiply(a: list[int], b: list[int]) -> list[int]:
    result = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            result[i + j] += ai * bj
    return result


def power_q(exponent: int) -> list[int]:
    result = [1]
    for _ in range(exponent):
        result = multiply(result, Q)
    return result


def falling(value: int, order: int) -> int:
    result = 1
    for offset in range(order):
        result *= value - offset
    return result


def hasse_at_minus_half(p: list[int], order: int) -> sp.Rational:
    return sum(
        sp.Integer(coefficient) * comb(j, order) * sp.Rational(-1, 2)**(j - order)
        for j, coefficient in enumerate(p)
        if j >= order
    )


jet_log_ratios = []
for stages in range(1, 11):
    columns = []
    for j in range(stages + 1):
        eisenstein, _, _ = transition.global_polynomial(6 + 6 * j)
        columns.append(multiply(power_q(stages - j), eisenstein))

    degree = len(columns[0]) - 1
    matrix = sp.Matrix(
        degree + 1,
        stages + 1,
        lambda i, j: columns[j][i],
    )
    assert matrix.rank() == stages + 1

    # Divisibility by F^s is equivalent to order-s vanishing at the three
    # cusps lambda=0,1,infinity.  Restricted to this column span, those 3s
    # conditions have rank exactly s.
    for order in range(1, stages + 2):
        conditions = []
        for derivative in range(order):
            conditions.append([
                falling(derivative, derivative) * column[derivative]
                for column in columns
            ])
        for derivative in range(order):
            conditions.append([
                sum(falling(j, derivative) * column[j]
                    for j in range(derivative, degree + 1))
                for column in columns
            ])
        for derivative in range(order):
            conditions.append([
                falling(derivative, derivative) * column[degree - derivative]
                for column in columns
            ])
        assert sp.Matrix(conditions).rank() == order

    smith = smith_normal_form(matrix, domain=ZZ)
    invariants = [abs(int(smith[i, i])) for i in range(stages + 1)]
    finite_index = prod(invariants)

    jet = sp.Matrix(
        stages + 1,
        stages + 1,
        lambda order, j: hasse_at_minus_half(columns[j], order),
    )
    determinant = abs(jet.det())
    ratio = determinant / finite_index
    assert ratio > 1
    jet_log_ratios.append(float(sp.log(ratio).evalf(30)))

assert [round(value, 3) for value in jet_log_ratios[:3]] == [1.789, 3.565, 7.391]
assert 56.3 < jet_log_ratios[-1] < 56.4

print("three-cycle columns have a full F-adic flag but expanding target jets through ten stages")
