"""Verify cusp Smith saturation and the mixed target Newton determinant."""

import importlib.util
from math import comb, log, prod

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
target = sp.Rational(-1, 2)
target_f = target * (1 - target)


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


def hasse(p: list[sp.Rational], order: int,
          point: sp.Rational) -> sp.Rational:
    return sum(
        coefficient * comb(j, order) * point**(j - order)
        for j, coefficient in enumerate(p)
        if j >= order
    )


log_products = []
for stages in range(1, 11):
    columns = []
    for j in range(stages + 1):
        eisenstein, _, _ = transition.global_polynomial(6 + 6 * j)
        columns.append(multiply(power_q(stages - j), eisenstein))

    coefficient_matrix = sp.Matrix(
        len(columns[0]), stages + 1,
        lambda i, j: columns[j][i],
    )
    smith = smith_normal_form(coefficient_matrix, domain=ZZ)
    smith_volume = prod(abs(int(smith[i, i])) for i in range(stages + 1))

    cusp_jet = sp.Matrix(
        stages + 1, stages + 1,
        lambda order, j: hasse(columns[j], order, sp.Integer(1)),
    )
    assert abs(int(cusp_jet.det())) == smith_volume

    # Cusp-normalized Newton columns W_s have Hasse jet delta_(a,s).
    change = cusp_jet.inv()
    log_product = 0.0
    variable = sp.symbols("variable")
    for s in range(stages + 1):
        newton = [
            sum(sp.Integer(columns[j][i]) * change[j, s]
                for j in range(stages + 1))
            for i in range(len(columns[0]))
        ]
        polynomial = sum(newton[i] * variable**i
                         for i in range(len(newton)))
        if s:
            divisor = (variable * (1 - variable))**s
            assert sp.rem(sp.Poly(polynomial, variable),
                          sp.Poly(divisor, variable)) == 0

        normalized_value = hasse(newton, 0, target) / target_f**s
        assert normalized_value != 0
        log_product += log(abs(int(normalized_value.p)))
        log_product -= log(int(normalized_value.q))

    log_products.append(log_product)

assert 3.8 < log_products[0] < 3.9
assert 80.3 < log_products[-1] < 80.5

print("cusp jets realize the full Smith volume; mixed Newton residual expands through m=10")
