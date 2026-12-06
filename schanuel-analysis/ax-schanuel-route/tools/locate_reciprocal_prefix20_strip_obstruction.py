"""Locate strip points where the prefix-20 determinant changes sign."""

from __future__ import annotations

import math

import mpmath as mp
import numpy as np
import sympy as sp

try:
    from .check_reciprocal_ferrers_lambda3 import X_INTERVAL
    from .check_reciprocal_ferrers_lambda5_prefix16 import C_INTERVAL
    from .derive_reciprocal_ferrers_lambda5_prefix18 import load_polynomial
    from .explore_reciprocal_ferrers_lambda3 import PAIRS, x, y
except ImportError:
    from check_reciprocal_ferrers_lambda3 import X_INTERVAL
    from check_reciprocal_ferrers_lambda5_prefix16 import C_INTERVAL
    from derive_reciprocal_ferrers_lambda5_prefix18 import load_polynomial
    from explore_reciprocal_ferrers_lambda3 import PAIRS, x, y


def normalized_float_coefficients(polynomial: sp.Poly) -> np.ndarray:
    terms = polynomial.as_dict()
    scale = max(abs(int(value)) for value in terms.values())
    result = np.zeros((polynomial.degree(x) + 1, polynomial.degree(y) + 1))
    for (i, j), value in terms.items():
        result[i, j] = float(sp.Rational(value, scale))
    return result


def exact_value(polynomial: sp.Poly, x_value: sp.Rational, c_value: sp.Rational):
    y_value = c_value / x_value
    return polynomial.eval({x: x_value, y: y_value})


def high_precision_value(
    polynomial: sp.Poly, x_value: mp.mpf, c_value: mp.mpf
) -> mp.mpf:
    terms = polynomial.as_dict()
    degree_x = polynomial.degree(x)
    degree_y = polynomial.degree(y)
    rows: dict[int, dict[int, int]] = {}
    for (i, j), coefficient in terms.items():
        rows.setdefault(i, {})[j] = int(coefficient)
    y_value = c_value / x_value
    result = mp.mpf(0)
    for i in range(degree_x, -1, -1):
        row = mp.mpf(0)
        row_terms = rows.get(i, {})
        for j in range(degree_y, -1, -1):
            row = row * y_value + row_terms.get(j, 0)
        result = result * x_value + row
    return result


def main() -> None:
    determinant = load_polynomial(
        "lambda5_prefix20_sylvester", tuple(PAIRS[:20])
    )
    assert determinant is not None
    coefficients = normalized_float_coefficients(determinant)

    x_values = np.linspace(float(X_INTERVAL[0]), float(X_INTERVAL[1]), 121)
    c_values = np.linspace(float(C_INTERVAL[0]), float(C_INTERVAL[1]), 121)
    xx, cc = np.meshgrid(x_values, c_values, indexing="ij")
    values = np.polynomial.polynomial.polyval2d(xx, cc / xx, coefficients)
    minimum_index = np.unravel_index(np.nanargmin(values), values.shape)
    maximum_index = np.unravel_index(np.nanargmax(values), values.shape)
    print(
        "coarse strip range:",
        float(values[minimum_index]),
        float(values[maximum_index]),
        flush=True,
    )

    negative_indices = np.argwhere(values < 0)
    assert len(negative_indices) > 0
    i, j = map(int, negative_indices[0])
    x0, x1 = X_INTERVAL
    c0, c1 = C_INTERVAL
    x_witness = x0 + (x1 - x0) * sp.Rational(i, 120)
    c_witness = c0 + (c1 - c0) * sp.Rational(j, 120)
    witness_value = exact_value(determinant, x_witness, c_witness)
    assert witness_value < 0
    print(
        "exact negative strip witness:",
        f"x={x_witness}",
        f"c={c_witness}",
        f"sign={sp.sign(witness_value)}",
        flush=True,
    )

    mp.mp.dps = 100
    logarithmic_c = mp.log(2) * mp.log(3)
    curve_x = [
        mp.log(2) * (1 + mp.mpf(k) / 500)
        for k in range(101)
    ]
    curve_values = [
        high_precision_value(determinant, x_value, logarithmic_c)
        for x_value in curve_x
    ]
    print(
        "100-digit actual-leaf range:",
        mp.nstr(min(curve_values), 25),
        mp.nstr(max(curve_values), 25),
        f"c~{mp.nstr(logarithmic_c, 30)}",
        f"minimum-r~{mp.nstr(curve_x[curve_values.index(min(curve_values))] / mp.log(2), 20)}",
        flush=True,
    )
    assert all(value > 0 for value in curve_values)


if __name__ == "__main__":
    main()
