"""Exact Bernstein certificate for the reciprocal Lambda_3 Wronskians.

The logarithmic-derivative Wronskians depend only on x = a*r and y = b/r.
The logarithm and chamber bounds used in Note 730 put them in the rational
rectangle

    69/100 <= x <= 21/25,
    109/120 <= y <= 11/10.

For each prefix of size 7 through 10 this script extracts the unique large
mixed factor and certifies its strict sign by exact rational Bernstein
subdivision.  No floating-point value is used for the certificate decision.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import comb

import sympy as sp

try:
    from .explore_reciprocal_ferrers_lambda3 import log_wronskian, x, y
except ImportError:
    from explore_reciprocal_ferrers_lambda3 import log_wronskian, x, y


u, v = sp.symbols("u v")
X_INTERVAL = (sp.Rational(69, 100), sp.Rational(21, 25))
Y_INTERVAL = (sp.Rational(109, 120), sp.Rational(11, 10))
TARGET_FACTOR_SIGNS = {7: 1, 8: 1, 9: -1, 10: 1}
TARGET_WRONSKIAN_SIGNS = {7: 1, 8: 1, 9: 1, 10: -1}
COARSE_BERNSTEIN_LOWER_BOUNDS = {
    7: sp.Rational(0),
    8: sp.Rational(0),
    9: sp.Rational(0),
    10: sp.Rational(0),
}


def mixed_factor(size: int) -> sp.Expr:
    _coefficient, factors = sp.factor_list(log_wronskian(size))
    candidates = [
        factor
        for factor, multiplicity in factors
        if multiplicity == 1 and sp.Poly(factor, x, y).total_degree() > 2
    ]
    assert len(candidates) == 1
    return candidates[0]


def bernstein_coefficients(
    polynomial: sp.Expr,
    x_interval: tuple[sp.Rational, sp.Rational],
    y_interval: tuple[sp.Rational, sp.Rational],
) -> tuple[list[list[sp.Rational]], sp.Poly]:
    x0, x1 = x_interval
    y0, y1 = y_interval
    x_scale = x1 - x0
    y_scale = y1 - y0
    original = sp.Poly(polynomial, x, y, domain=sp.QQ)

    # Apply x=x0+x_scale*u and y=y0+y_scale*v directly to the
    # coefficient table.  This is the exact binomial formula and avoids the
    # very large intermediate expression produced by symbolic substitution.
    after_x: dict[tuple[int, int], sp.Rational] = {}
    for (x_power, y_power), coefficient in original.as_dict().items():
        for u_power in range(x_power + 1):
            index = (u_power, y_power)
            after_x[index] = after_x.get(index, sp.Rational(0)) + (
                coefficient
                * comb(x_power, u_power)
                * x0 ** (x_power - u_power)
                * x_scale**u_power
            )

    power: dict[tuple[int, int], sp.Rational] = {}
    for (u_power, y_power), coefficient in after_x.items():
        for v_power in range(y_power + 1):
            index = (u_power, v_power)
            power[index] = power.get(index, sp.Rational(0)) + (
                coefficient
                * comb(y_power, v_power)
                * y0 ** (y_power - v_power)
                * y_scale**v_power
            )
    power = {index: value for index, value in power.items() if value != 0}
    transformed = sp.Poly.from_dict(power, (u, v), domain=sp.QQ)
    degree_u = transformed.degree(u)
    degree_v = transformed.degree(v)
    after_u = [
        [sp.Rational(0) for _ in range(degree_v + 1)]
        for _ in range(degree_u + 1)
    ]
    for k in range(degree_u + 1):
        for j in range(degree_v + 1):
            after_u[k][j] = sum(
                power.get((i, j), 0)
                * sp.Rational(comb(k, i), comb(degree_u, i))
                for i in range(k + 1)
            )

    result: list[list[sp.Rational]] = []
    for k in range(degree_u + 1):
        row: list[sp.Rational] = []
        for ell in range(degree_v + 1):
            value = sum(
                after_u[k][j]
                * sp.Rational(comb(ell, j), comb(degree_v, j))
                for j in range(ell + 1)
            )
            row.append(value)
        result.append(row)
    return result, transformed


def bernstein_to_power(
    coefficients: list[list[sp.Rational]],
) -> dict[tuple[int, int], sp.Rational]:
    """Invert the tensor Bernstein transform exactly, one axis at a time.

    The previous four-loop implementation expanded every tensor basis
    function separately.  Separability gives the same rational identity in
    two cubic passes, which matters for the 63 by 63 degree-four certificate.
    """
    degree_u = len(coefficients) - 1
    degree_v = len(coefficients[0]) - 1
    after_u = [
        [sp.Rational(0) for _ in range(degree_v + 1)]
        for _ in range(degree_u + 1)
    ]
    for i in range(degree_u + 1):
        for ell in range(degree_v + 1):
            after_u[i][ell] = sum(
                coefficients[k][ell]
                * comb(degree_u, k)
                * comb(degree_u - k, i - k)
                * (-1) ** (i - k)
                for k in range(i + 1)
            )

    result: dict[tuple[int, int], sp.Rational] = {}
    for i in range(degree_u + 1):
        for j in range(degree_v + 1):
            value = sum(
                after_u[i][ell]
                * comb(degree_v, ell)
                * comb(degree_v - ell, j - ell)
                * (-1) ** (j - ell)
                for ell in range(j + 1)
            )
            if value != 0:
                result[i, j] = value
    return result


def split_curve(values: list[sp.Rational]) -> tuple[list[sp.Rational], list[sp.Rational]]:
    levels = [values]
    while len(levels[-1]) > 1:
        previous = levels[-1]
        levels.append([(previous[i] + previous[i + 1]) / 2 for i in range(len(previous) - 1)])
    degree = len(values) - 1
    left = [levels[level][0] for level in range(degree + 1)]
    right = [levels[degree - index][index] for index in range(degree + 1)]
    return left, right


def split_x(
    coefficients: list[list[sp.Rational]],
) -> tuple[list[list[sp.Rational]], list[list[sp.Rational]]]:
    rows = len(coefficients)
    columns = len(coefficients[0])
    left = [[sp.Rational(0) for _ in range(columns)] for _ in range(rows)]
    right = [[sp.Rational(0) for _ in range(columns)] for _ in range(rows)]
    for column in range(columns):
        curve = [coefficients[row][column] for row in range(rows)]
        left_curve, right_curve = split_curve(curve)
        for row in range(rows):
            left[row][column] = left_curve[row]
            right[row][column] = right_curve[row]
    return left, right


def split_y(
    coefficients: list[list[sp.Rational]],
) -> tuple[list[list[sp.Rational]], list[list[sp.Rational]]]:
    left: list[list[sp.Rational]] = []
    right: list[list[sp.Rational]] = []
    for row in coefficients:
        left_curve, right_curve = split_curve(row)
        left.append(left_curve)
        right.append(right_curve)
    return left, right


@dataclass(frozen=True)
class CertificateStats:
    boxes: int
    max_depth: int
    minimum_lower_bound: sp.Rational


def certify_sign(
    coefficients: list[list[sp.Rational]], target_sign: int, depth_limit: int = 24
) -> CertificateStats:
    stack = [(coefficients, 0)]
    certified_boxes = 0
    maximum_depth = 0
    minimum_lower_bound: sp.Rational | None = None

    while stack:
        current, depth = stack.pop()
        signed = [target_sign * value for row in current for value in row]
        lower_bound = min(signed)
        if lower_bound > 0:
            certified_boxes += 1
            maximum_depth = max(maximum_depth, depth)
            if minimum_lower_bound is None or lower_bound < minimum_lower_bound:
                minimum_lower_bound = lower_bound
            continue
        if depth >= depth_limit:
            raise AssertionError(
                f"Bernstein sign not certified by depth {depth_limit}; "
                f"lower coefficient is {lower_bound}"
            )
        children = split_x(current) if depth % 2 == 0 else split_y(current)
        stack.extend((child, depth + 1) for child in children)

    assert minimum_lower_bound is not None
    return CertificateStats(certified_boxes, maximum_depth, minimum_lower_bound)


def wronskian_sign_from_factors(size: int) -> int:
    determinant = log_wronskian(size)
    coefficient, factors = sp.factor_list(determinant)
    sign = int(sp.sign(coefficient))
    for factor, multiplicity in factors:
        if sp.Poly(factor, x, y).total_degree() > 2:
            factor_sign = TARGET_FACTOR_SIGNS[size]
        elif factor == x - y:
            factor_sign = -1
        else:
            # x, y, x+y are strictly positive on the rectangle.
            factor_sign = 1
        sign *= factor_sign**multiplicity
    return int(sign)


def main() -> None:
    for size in range(7, 11):
        factor = mixed_factor(size)
        coefficients, transformed = bernstein_coefficients(factor, X_INTERVAL, Y_INTERVAL)
        assert bernstein_to_power(coefficients) == transformed.as_dict()
        stats = certify_sign(coefficients, TARGET_FACTOR_SIGNS[size])
        assert stats.minimum_lower_bound > COARSE_BERNSTEIN_LOWER_BOUNDS[size]
        actual_sign = wronskian_sign_from_factors(size)
        assert actual_sign == TARGET_WRONSKIAN_SIGNS[size]
        print(
            f"prefix {size}: factor sign {TARGET_FACTOR_SIGNS[size]:+d}, "
            f"Wronskian sign {actual_sign:+d}, boxes={stats.boxes}, "
            f"depth={stats.max_depth}, "
            f"Bernstein lower bound>{COARSE_BERNSTEIN_LOWER_BOUNDS[size]} "
            f"(actual~{float(stats.minimum_lower_bound):.6g})"
        )
    print("reciprocal Ferrers Lambda_3 exact Bernstein certificate: accepted")


if __name__ == "__main__":
    main()
