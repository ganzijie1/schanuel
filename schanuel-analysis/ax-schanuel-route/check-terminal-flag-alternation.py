"""Verify the alternating terminal line of the three-cycle F-adic flag."""

import importlib.util
from math import comb

import sympy as sp


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)

X, Y = sp.symbols("X Y")
Q = [-2, 3, 3, -2]
F = X * Y * (X - Y)
E4 = X**2 - X * Y + Y**2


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


def hasse_at_one(p: list[int], order: int) -> int:
    return sum(coefficient * comb(j, order)
               for j, coefficient in enumerate(p) if j >= order)


for stages in range(1, 11):
    columns = []
    for j in range(stages + 1):
        eisenstein, _, _ = transition.global_polynomial(6 + 6 * j)
        columns.append(multiply(power_q(stages - j), eisenstein))

    cusp_jet = sp.Matrix(
        stages + 1, stages + 1,
        lambda order, j: hasse_at_one(columns[j], order),
    )
    change = cusp_jet.inv()

    terminal_coefficients = [
        sum(sp.Integer(columns[j][i]) * change[j, stages]
            for j in range(stages + 1))
        for i in range(len(columns[0]))
    ]
    degree = len(terminal_coefficients) - 1
    terminal = sum(
        terminal_coefficients[i] * X**(degree - i) * Y**i
        for i in range(degree + 1)
    )
    quotient = sp.cancel(terminal / F**stages)

    expected = Y * E4 if stages % 2 == 0 else (2 * X - Y) * E4
    ratio = sp.cancel(quotient / expected)
    assert not ratio.has(X, Y)

print("terminal F-adic line alternates between Y E4 and (2X-Y) E4 through m=10")
