"""Exact checks for the fixed-denominator marked residue formula.

The script compares four descriptions of the corner extrapolation weight:
the original jet Gram matrix, the principal-part projection, a moving
polynomial R, and an integer bordered residue-Gram determinant.
"""

from __future__ import annotations

import argparse
from math import factorial, gcd

import sympy as sp


def falling(h: int, r: int) -> int:
    if h < r:
        return 0
    return factorial(h) // factorial(h - r)


def jet_data(s: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    order = s * s // 2
    matrix = sp.zeros(order, s * s)
    for h in range(order):
        for j in range(s):
            for r in range(s):
                matrix[h, j * s + r] = falling(h, r) * j ** (h - r) if h >= r else 0
    endpoint = sp.Matrix([s**h for h in range(order)])
    corner = matrix[:, s * s - 1]
    return matrix, endpoint, corner


def partial_part_vector(
    numerator: sp.Expr, denominator: sp.Expr, z: sp.Symbol, s: int
) -> sp.Matrix:
    """Return a_(j,m)/(m-1)! ordered by j, then m=1,...,s."""
    values: list[sp.Expr] = []
    for j in range(s):
        local_denominator = sp.cancel(denominator / (z - j) ** s)
        regular_part = sp.cancel(numerator / local_denominator)
        for m in range(1, s + 1):
            derivative_order = s - m
            coefficient = (
                sp.diff(regular_part, z, derivative_order).subs(z, j)
                / factorial(derivative_order)
            )
            values.append(sp.cancel(coefficient / factorial(m - 1)))
    return sp.Matrix(values)


def lcm(left: int, right: int) -> int:
    return abs(left * right) // gcd(left, right)


def check_s(s: int) -> dict[str, object]:
    z = sp.symbols("z")
    dimension = s * s
    order = dimension // 2
    kernel_dimension = dimension - order
    q = sp.expand(sp.prod((z - j) ** s for j in range(s)))
    q_at_s = int(q.subs(z, s))

    # D has the first M moments s^h.  E is the corner unit vector.
    d_numerator = sp.cancel((q - q_at_s) / (z - s))
    e_numerator = sp.cancel(factorial(s - 1) * q / (z - (s - 1)) ** s)
    d_vector = partial_part_vector(d_numerator, q, z, s)
    e_vector = partial_part_vector(e_numerator, q, z, s)
    assert e_vector == sp.eye(dimension)[:, dimension - 1]

    matrix, endpoint, corner = jet_data(s)
    assert matrix * d_vector == endpoint
    assert matrix * e_vector == corner

    # H_L consists exactly of numerators of degree < L.
    residue_matrix = sp.Matrix.hstack(
        *[
            partial_part_vector(z**degree, q, z, s)
            for degree in range(kernel_dimension)
        ]
    )
    assert matrix * residue_matrix == sp.zeros(order, kernel_dimension)
    gram = residue_matrix.T * residue_matrix
    mixed = residue_matrix.T * d_vector
    assert gram.det() > 0

    projection_coefficients = gram.inv() * mixed
    d_minimum = d_vector - residue_matrix * projection_coefficients
    xi = residue_matrix * (gram.inv() * residue_matrix.T * e_vector)
    evaluation = sp.Matrix([(s - 1) ** k for k in range(kernel_dimension)])
    factorial_scale = factorial(s - 1) ** (s + 1)
    xi_norm_squared = sp.cancel((xi.T * xi)[0])
    assert xi_norm_squared == sp.cancel(
        (evaluation.T * gram.inv() * evaluation)[0] / factorial_scale**2
    )
    assert xi_norm_squared > 0
    weight_projection = sp.cancel((e_vector.T * d_minimum)[0])
    weight_phase = sp.cancel((d_vector.T * (e_vector - xi))[0])
    assert weight_projection == weight_phase

    weight_direct = sp.cancel(
        (corner.T * (matrix * matrix.T).inv() * endpoint)[0]
    )
    assert weight_projection == weight_direct

    # R=Q-(z-s)n_min has degree <= L, R(s)=Q(s), and w=R(s-1)/F.
    n_minimum = sp.expand(
        d_numerator
        - sum(projection_coefficients[k] * z**k for k in range(kernel_dimension))
    )
    moving = sp.expand(q - (z - s) * n_minimum)
    assert sp.degree(moving, z) <= kernel_dimension
    assert moving.subs(z, s) == q_at_s
    weight_moving = sp.cancel(moving.subs(z, s - 1) / factorial_scale)
    assert weight_moving == weight_direct

    # Clear the residue matrix once.  This makes the determinant formula
    # integral without changing H^{-1}d.
    clear = 1
    for entry in list(residue_matrix) + list(d_vector):
        clear = lcm(clear, int(sp.denom(entry)))
    residue_integer = residue_matrix * clear
    d_integer = d_vector * clear
    assert all(entry.is_Integer for entry in residue_integer)
    assert all(entry.is_Integer for entry in d_integer)
    gram_integer = residue_integer.T * residue_integer
    mixed_integer = residue_integer.T * d_integer
    bordered = gram_integer.row_join(mixed_integer)
    bordered = bordered.col_join(
        sp.Matrix(1, kernel_dimension + 1, lambda _, col: evaluation[col] if col < kernel_dimension else q_at_s)
    )
    bordered_det = int(bordered.det())
    gram_det = int(gram_integer.det())
    weight_determinant = sp.Rational(bordered_det, factorial_scale * gram_det)
    assert weight_determinant == weight_direct

    return {
        "s": s,
        "L": kernel_dimension,
        "weight": weight_direct,
        "positive": weight_direct > 0,
        "clear": clear,
        "gram_det_digits": len(str(abs(gram_det))),
        "bordered_det_digits": len(str(abs(bordered_det))),
        "moving_degree": sp.degree(moving, z),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=4)
    arguments = parser.parse_args()
    for s in range(2, arguments.max_s + 1):
        record = check_s(s)
        print(
            "s={s} L={L} w={weight} positive={positive} "
            "clear={clear} det_digits={gram_det_digits}/{bordered_det_digits} "
            "degR={moving_degree}".format(**record)
        )
    print("PASS: fixed-denominator marked residue identities")


if __name__ == "__main__":
    main()
