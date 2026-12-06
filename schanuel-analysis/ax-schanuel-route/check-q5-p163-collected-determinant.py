#!/usr/bin/env python3
"""Exact collected determinant over F_163((t)), t=q^(1/10), for Note 485.

Requires python-flint.  This computes matrix entries first and then performs
DVR Gaussian elimination; it does not inspect isolated Cauchy--Binet terms.
"""

import argparse
import time

from flint import fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx


P = 163
SIZE = 24
EXPECTED_PIVOTS = [
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
    16, 19, 23, 25, 28, 32, 34, 37, 41, 50, 55, 60, 70, 75,
]


def contexts():
    base_poly = fmpz_mod_poly_ctx(P)([1, -1, 1, -1, 1])
    assert base_poly.is_irreducible()  # Phi_10 is irreducible since ord_10(163)=4.
    field = fq_default_ctx(
        modulus=base_poly, var="z", fq_type="FQ_NMOD"
    )
    ring = fq_default_poly_ctx(field)
    zeta = field.gen()
    assert zeta**10 == field.one()
    assert zeta**5 == -field.one()
    return field, ring, zeta


def build_matrix(weight, precision, field, ring, zeta):
    zero = field.zero()
    # Ordered exactly as in Note 485: two complete mu_10 layers, followed by
    # the four inversion classes in the terminal layer.
    columns = (
        [(1, zeta**j) for j in range(10)]
        + [(3, zeta**j) for j in range(10)]
        + [(5, zeta**j) for j in range(1, 5)]
    )

    def entry(row_weight, a, c):
        coefficients = [zero] * precision
        m = 1
        while a * m < precision or (10 - a) * m < precision:
            scalar = field(pow(m % P, row_weight - 1, P))
            c_power = c**m
            branches = (
                (a * m, scalar * c_power),
                ((10 - a) * m, scalar * (c_power**-1)),
            )
            # 1/(1-q^m) = sum_j t^(10mj).
            for initial_degree, coefficient in branches:
                for degree in range(initial_degree, precision, 10 * m):
                    coefficients[degree] += coefficient
            m += 1
        return ring(coefficients)

    return [
        [entry(weight + 6 * i, a, c) for a, c in columns]
        for i in range(SIZE)
    ]


def determinant_dvr(matrix, precision, field, ring):
    zero = field.zero()

    def valuation(series):
        for degree in range(min(len(series), precision)):
            # fq_default objects do not use Python truth testing for zero.
            if series[degree] != zero:
                return degree
        return precision

    pivot_valuations = []
    leading_unit = field.one()
    sign = 1

    for k in range(SIZE):
        pivot_value, (pivot_row, pivot_column) = min(
            (valuation(matrix[i][j]), (i, j))
            for i in range(k, SIZE)
            for j in range(k, SIZE)
        )
        if pivot_value == precision:
            raise RuntimeError(
                f"precision {precision} exhausted after {k} pivots"
            )

        if pivot_row != k:
            matrix[k], matrix[pivot_row] = matrix[pivot_row], matrix[k]
            sign = -sign
        if pivot_column != k:
            for row in matrix:
                row[k], row[pivot_column] = row[pivot_column], row[k]
            sign = -sign

        pivot = matrix[k][k]
        leading_unit *= pivot[pivot_value]
        inverse_unit = pivot.right_shift(pivot_value).inverse_series_trunc(
            precision - pivot_value
        )

        for i in range(k + 1, SIZE):
            column_entry = matrix[i][k]
            if column_entry == ring.zero():
                continue
            assert valuation(column_entry) >= pivot_value
            quotient = column_entry.right_shift(pivot_value).mul_low(
                inverse_unit, precision - pivot_value
            )
            for j in range(k, SIZE):
                matrix[i][j] = matrix[i][j].sub_trunc(
                    quotient.mul_low(matrix[k][j], precision), precision
                )
        pivot_valuations.append(pivot_value)

    if sign < 0:
        leading_unit = -leading_unit
    return sum(pivot_valuations), pivot_valuations, leading_unit


def run_case(weight, precision):
    field, ring, zeta = contexts()
    matrix = build_matrix(weight, precision, field, ring, zeta)
    valuation, pivots, unit = determinant_dvr(matrix, precision, field, ring)
    assert pivots == EXPECTED_PIVOTS
    assert valuation == 620
    assert precision > valuation
    expected_unit = {6: 147, 48: 130}[weight]
    assert unit == field(expected_unit)
    return valuation, pivots, unit


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--precision", type=int, default=630,
        help="absolute t-adic precision; must exceed the certified valuation 620",
    )
    args = parser.parse_args()
    if args.precision <= 620:
        raise SystemExit("precision must exceed 620 for a certified result")

    for weight in (6, 48):
        started = time.time()
        valuation, pivots, unit = run_case(weight, args.precision)
        print(
            f"K={weight}: v_t(det)={valuation}, v_q(det)={valuation // 10}, "
            f"leading unit={unit}, pivots={pivots}, "
            f"precision={args.precision}, seconds={time.time() - started:.2f}"
        )
    print("All collected-coefficient checks passed.")


if __name__ == "__main__":
    main()
