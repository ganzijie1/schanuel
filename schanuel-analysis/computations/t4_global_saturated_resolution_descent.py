"""Low-memory checks for the global saturated-resolution descent route."""

from __future__ import annotations

from math import comb

import sympy as sp


def derivative_matrix(max_degree: int, variable: str) -> sp.Matrix:
    """Derivative on monomials x^a y^b of total degree at most max_degree."""
    basis = [(a, b) for d in range(max_degree + 1) for a in range(d + 1)
             for b in [d - a]]
    index = {monomial: position for position, monomial in enumerate(basis)}
    matrix = sp.zeros(len(basis))
    coordinate = 0 if variable == "x" else 1
    for column, exponent in enumerate(basis):
        power = exponent[coordinate]
        if power:
            target = list(exponent)
            target[coordinate] -= 1
            matrix[index[tuple(target)], column] = power
    return matrix


def global_x_contraction(max_degree: int):
    target = [(a, b) for d in range(max_degree + 1) for a in range(d + 1)
              for b in [d - a]]
    source = [(a, b) for d in range(max_degree) for a in range(d + 1)
              for b in [d - a]]
    target_index = {monomial: position for position, monomial in enumerate(target)}
    source_index = {monomial: position for position, monomial in enumerate(source)}

    differential = sp.zeros(len(target), len(source))
    for column, (a, b) in enumerate(source):
        differential[target_index[(a + 1, b)], column] = 1

    projection = sp.zeros(len(target))
    for position, (a, _b) in enumerate(target):
        if a == 0:
            projection[position, position] = 1

    homotopy = sp.zeros(len(source), len(target))
    for column, (a, b) in enumerate(target):
        if a:
            homotopy[source_index[(a - 1, b)], column] = 1

    assert differential * homotopy == sp.eye(len(target)) - projection
    assert homotopy * differential == sp.eye(len(source))
    return differential, homotopy, projection


def hom_derivative(matrix, connection_out, connection_in):
    return connection_out * matrix - matrix * connection_in


def connection_hasse(matrix, order, connection_out, connection_in):
    derivatives = [matrix]
    for _ in range(order):
        derivatives.append(
            hom_derivative(derivatives[-1], connection_out, connection_in)
        )
    rows, columns = matrix.shape
    result = sp.zeros((order + 1) * rows, (order + 1) * columns)
    for row_order in range(order + 1):
        for column_order in range(row_order + 1):
            block = comb(row_order, column_order) * derivatives[
                row_order - column_order
            ]
            result[
                row_order * rows:(row_order + 1) * rows,
                column_order * columns:(column_order + 1) * columns,
            ] = block
    return result


def check_saturated_global_model():
    # (xy):y^infinity=(x).  The global resolution uses multiplication by x,
    # so its matrices and all derivatives contain no growing power of y.
    records = {}
    for degree in range(1, 7):
        differential, homotopy, projection = global_x_contraction(degree)
        connection_0 = derivative_matrix(degree, "x")
        connection_1 = derivative_matrix(degree - 1, "x")
        constant = sp.zeros(differential.rows, 1)
        constant[0, 0] = 1
        assert projection * constant == constant
        for order in range(5):
            jd = connection_hasse(
                differential, order, connection_0, connection_1
            )
            jh = connection_hasse(homotopy, order, connection_1, connection_0)
            jp = connection_hasse(projection, order, connection_0, connection_0)
            assert jd * jh == sp.eye(jd.rows) - jp
            assert jh * jd == sp.eye(jd.cols)
            assert all(value.q == 1 for value in jd)
            assert all(value.q == 1 for value in jh)
        records[degree] = {
            "jet_order": 4,
            "clearing_factor": 1,
            "s_power_used": 0,
        }
    return records


def check_nonmonic_integral_cost():
    # Normal form for 2x-y replaces x^a by y^a/2^a.  The common denominator
    # of a cumulative degree-T window is exactly 2^T.
    records = {}
    x, y = sp.symbols("x y")
    for degree in range(1, 9):
        normal_forms = [sp.expand((y / 2) ** a * y ** b)
                        for a in range(degree + 1)
                        for b in range(degree + 1 - a)]
        denominator = 1
        for polynomial in normal_forms:
            for coefficient in sp.Poly(polynomial, x, y).coeffs():
                denominator = sp.ilcm(denominator, int(sp.denom(coefficient)))
        assert denominator == 2 ** degree
        records[degree] = denominator
    return records


def main() -> None:
    saturated = check_saturated_global_model()
    nonmonic = check_nonmonic_integral_cost()
    print({
        "saturation_example": "(xy):y^infinity=(x)",
        "global_polynomial_resolution": True,
        "no_s_to_h_support_collar": True,
        "saturated_window_records": saturated,
        "nonmonic_relation": "2x-y",
        "sharp_clearing_factors": nonmonic,
        "constant_augmentation_checked": True,
        "literal_production_attachment_checked": False,
        "crc1_or_gate_i_closed": False,
        "T4_GLOBAL_SATURATED_RESOLUTION_DESCENT": "PASS",
    })


if __name__ == "__main__":
    main()
