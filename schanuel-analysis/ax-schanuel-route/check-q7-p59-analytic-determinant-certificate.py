#!/usr/bin/env python3
"""Finite verifier for a genuine Q=7,p=59 Mahler determinant certificate.

This checker never interpolates the raw weight samples.  It accepts the
constant Mahler matrix B_0 and C_1=B_1/59.  Its conclusions are conditional
on a separately proved all-order expansion

    B(s) = sum_m 59^m C_m binom(s,m),  C_m integral and bounded.

Without --certificate it runs two synthetic 48 by 48 self-tests only.
"""

import argparse
import json
from pathlib import Path

from flint import fmpz_mod_ctx, fmpz_mod_mat


P = 59
N = 48
PRECISION = 3
MODULUS = P**PRECISION


def determinant_mod(matrix, modulus):
    context = fmpz_mod_ctx(modulus)
    return int(fmpz_mod_mat(
        [[entry % modulus for entry in row] for row in matrix], context
    ).det())


def add_scaled(left, right, scale, modulus):
    return [
        [
            (left[row][column] + scale * right[row][column]) % modulus
            for column in range(N)
        ]
        for row in range(N)
    ]


def submatrix(matrix, rows, columns):
    return [[matrix[row][column] for column in columns] for row in rows]


def validate_matrix(matrix, name):
    assert len(matrix) == N, f"{name} must have {N} rows"
    assert all(len(row) == N for row in matrix), (
        f"every {name} row must have {N} entries"
    )


def verify_certificate(certificate, label):
    assert certificate["prime"] == P
    assert certificate["size"] == N
    b0 = certificate["mahler_0"]
    c1 = certificate["mahler_1_div_p"]
    rows = certificate["minor_rows"]
    columns = certificate["minor_columns"]
    validate_matrix(b0, "mahler_0")
    validate_matrix(c1, "mahler_1_div_p")
    assert len(rows) == len(columns) == N - 1
    assert len(set(rows)) == len(set(columns)) == N - 1
    assert all(0 <= index < N for index in rows + columns)

    minor = determinant_mod(submatrix(b0, rows, columns), P)
    assert minor != 0, "the declared 47-minor is not a unit"

    det0 = determinant_mod(b0, MODULUS)
    assert det0 % P == 0, "det(B_0) is not divisible by 59"
    d0 = det0 // P % P

    b1_value = add_scaled(b0, c1, P, MODULUS)
    det1 = determinant_mod(b1_value, MODULUS)
    difference = (det1 - det0) % MODULUS
    assert difference % P == 0
    slope = difference // P % P
    assert slope != 0, "the certified first Mahler slope is not a unit"
    root = -d0 * pow(slope, -1, P) % P

    # Higher Mahler terms are multiples of 59^2.  Therefore this evaluation
    # has the same det(B)/59 reduction as the full analytic matrix at s=root.
    root_matrix = add_scaled(b0, c1, P * root, MODULUS)
    root_det = determinant_mod(root_matrix, P**2)
    assert root_det % (P**2) == 0

    print(
        f"{label}: unit 47-minor={minor}, D(0)={d0}, "
        f"certified slope={slope}, simple residue root={root}"
    )
    return root


def synthetic_certificate(slope, root):
    b0 = [[0] * N for _ in range(N)]
    c1 = [[0] * N for _ in range(N)]
    for index in range(N - 1):
        b0[index][index] = 1
    b0[-1][-1] = P * (-root * slope % P)
    c1[-1][-1] = slope
    return {
        "prime": P,
        "size": N,
        "mahler_0": b0,
        "mahler_1_div_p": c1,
        "minor_rows": list(range(N - 1)),
        "minor_columns": list(range(N - 1)),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--certificate", type=Path,
        help="JSON containing genuine Katz Mahler matrices and a fixed minor",
    )
    arguments = parser.parse_args()
    if arguments.certificate is None:
        assert verify_certificate(
            synthetic_certificate(11, 55), "synthetic branch K0=4"
        ) == 55
        assert verify_certificate(
            synthetic_certificate(39, 52), "synthetic branch K0=32"
        ) == 52
        print(
            "SELF-TEST ONLY: no Katz packet certificate was supplied; "
            "this makes no claim about the raw or analytic Q=7 packet."
        )
        return

    certificate = json.loads(arguments.certificate.read_text(encoding="utf-8"))
    verify_certificate(certificate, str(arguments.certificate))
    print(
        "Finite algebra checks passed.  Measure provenance and the all-order "
        "bound B_m in 59^m M_48 remain theorem obligations outside this JSON."
    )


if __name__ == "__main__":
    main()
