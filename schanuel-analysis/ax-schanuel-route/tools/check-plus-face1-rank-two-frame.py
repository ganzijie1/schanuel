#!/usr/bin/env python3
"""Exact skew rank-two/Jacobi reconstruction of the plus FACE-1 block."""

import argparse
import importlib.util
from pathlib import Path

from sympy import Matrix, Rational, symbols, expand, factor, series, zeros


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "folded", HERE / "check-face1-folded-pade-equivalence.py")
FOLDED = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FOLDED)
T_VAR = symbols("T")


def terminal_matrix(s, L):
    n, B = s + 1, 2 * L + 1
    a_series = sum(Rational((-1) ** degree, degree + 1) * T_VAR ** degree
                   for degree in range(3 * B + 3))
    h_series = series(1 / a_series, T_VAR, 0, B).removeO().expand()

    def kernel(row, column):
        truncated = series(h_series * T_VAR ** column,
                           T_VAR, 0, B).removeO()
        return expand(a_series * truncated).coeff(T_VAR, B + row)

    functional = Matrix([[kernel(row, column) for column in range(n)]
                         for row in range(n)])
    reversal = zeros(n)
    for index in range(n):
        reversal[index, n - 1 - index] = 1
    flag = functional * reversal

    vectors, alphas = [], []
    for diagonal in range(n):
        vector = zeros(n, 1)
        vector[diagonal] = 1
        if diagonal:
            vector[:diagonal, 0] = (
                -flag[:diagonal, :diagonal].inv()
                * flag[:diagonal, diagonal])
        vectors.append(vector)
        alphas.append((flag * vector)[diagonal, 0])

    columns = []
    for diagonal in range(s):
        skew_frame = (
            vectors[diagonal] * vectors[diagonal + 1].T
            - vectors[diagonal + 1] * vectors[diagonal].T
        ) / alphas[diagonal]
        low_row = [skew_frame[0, n - 1 - degree]
                   for degree in range(n)]
        columns.append([
            sum(h_series.coeff(T_VAR, output - degree) * low_row[degree]
                for degree in range(n) if output >= degree)
            for output in range(B - n, B - 1)
        ])
    return Matrix(s, s, lambda row, column: columns[column][row])


def actual_schur(s, L):
    B, Q = 2 * L + 1, 2 * L + 1 + s
    order = (2 * s - L + 2) // 2
    u0, v0 = s + 1, B - s - 1
    base = [(u, v) for u in range(B) for v in range(B)
            if u + v < Q and (u, v) < (u0, v0)]
    candidates = [(u0, v0 + offset) for offset in range(order)]
    old_rows = [(q - k, k) for q in range(Q) for k in range(q + 1)]
    current_rows = [(Q - k, k) for k in range(order)]
    return FOLDED.schur_remainder(
        old_rows, current_rows, base, candidates,
        lambda p, k, u, v: FOLDED.gauge_entry(p, k, u, v, 1))


def audit(s, L):
    order = (2 * s - L + 2) // 2
    assert 0 <= order <= s
    terminal = terminal_matrix(s, L)
    reversal = zeros(order)
    for index in range(order):
        reversal[index, order - 1 - index] = 1
    # A^T=-A contributes the overall minus sign.
    predicted = (-reversal
                 * terminal.inv()[s - order:s, 0:order])
    actual = actual_schur(s, L)
    assert predicted == actual
    complement = s - order
    southwest = (terminal[order:s, 0:complement].det()
                 if complement else Rational(1))
    assert terminal.det() and southwest
    return {
        "s": s,
        "L": L,
        "order": order,
        "det_terminal": str(factor(terminal.det())),
        "det_southwest": str(factor(southwest)),
        "det_face1": str(factor(actual.det())),
        "full_schur_matrix_equal": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", type=int)
    parser.add_argument("degrees", nargs="+", type=int)
    args = parser.parse_args()
    for degree in args.degrees:
        print(audit(args.s, degree), flush=True)
    print("PASS: plus FACE-1 is the Jacobi southwest minor of the frame")
