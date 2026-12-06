"""Check exact target Hankel determinants before and after N_k normalization."""

import importlib.util
from math import log

import sympy as sp


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)


raw = []
normalized = []
for index in range(19):
    coefficients, _, content = transition.global_polynomial(6 + 6 * index)
    value = sum(sp.Rational(coefficient) * sp.Rational(-1, 2)**j
                for j, coefficient in enumerate(coefficients))
    raw.append(value)
    normalized.append(value / content)


raw_logs = []
for size in range(1, 7):
    raw_det = sp.Matrix(
        size, size, lambda i, j: raw[i + j]
    ).det()
    raw_logs.append(log(abs(int(raw_det.p))) - log(int(raw_det.q)))

assert [round(value, 3) for value in raw_logs] == [
    -0.134, 13.726, 52.219, 118.316, 219.111, 351.401
]
normalized_logs = []
for size in range(1, 11):
    normalized_det = sp.polys.matrices.DomainMatrix.from_Matrix(sp.Matrix(
        size, size, lambda i, j: normalized[i + j]
    )).det()
    normalized_logs.append(
        log(abs(int(normalized_det.p))) - log(int(normalized_det.q))
    )

assert [round(value, 3) for value in normalized_logs] == [
    -0.134, -3.622, -7.835, -20.106, -43.103,
    -80.684, -124.954, -183.000, -255.309, -342.226,
]

print("Bernoulli-normalized Eisenstein Hankel blocks contract through size ten")
