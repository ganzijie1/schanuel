"""Compute exact normalized Hankel determinants in the moving weight window."""

from math import ceil
import importlib.util

import sympy as sp


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)


for size in range(2, 11):
    start_weight = 6 * ceil((2 * size + 1) / 6)
    values = []
    for index in range(2 * size - 1):
        weight = start_weight + 6 * index
        coefficients, _, content = transition.global_polynomial(weight)
        value = sum(
            sp.Rational(coefficient) * sp.Rational(-1, 2) ** power
            for power, coefficient in enumerate(coefficients)
        )
        values.append(value / content)

    determinant = sp.polys.matrices.DomainMatrix.from_Matrix(
        sp.Matrix(size, size, lambda i, j: values[i + j])
    ).det()
    log_abs = sp.N(sp.log(abs(determinant)), 15)
    print(f"size={size:2d}; start_weight={start_weight:2d}; log_abs={log_abs}")
