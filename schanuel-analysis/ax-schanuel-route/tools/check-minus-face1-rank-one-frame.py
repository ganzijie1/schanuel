#!/usr/bin/env python3
"""Exact rank-one-frame/Jacobi reconstruction of the minus FACE-1 block."""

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
    B = 2 * L + 1
    a_series = sum(Rational((-1) ** degree, degree + 1) * T_VAR ** degree
                   for degree in range(3 * B + 3))
    h_series = series(1 / a_series, T_VAR, 0, B).removeO().expand()

    def kernel(row, column):
        truncated = series(h_series * T_VAR ** column,
                           T_VAR, 0, B).removeO()
        return expand(a_series * truncated).coeff(T_VAR, B + row)

    functional = Matrix([[kernel(row, column) for column in range(s)]
                         for row in range(s)])
    reversal = zeros(s)
    for index in range(s):
        reversal[index, s - 1 - index] = 1
    flag = functional * reversal

    columns = []
    for diagonal in range(s):
        vector = zeros(s, 1)
        vector[diagonal] = 1
        if diagonal:
            vector[:diagonal, 0] = (
                -flag[:diagonal, :diagonal].inv()
                * flag[:diagonal, diagonal])
        alpha = (flag * vector)[diagonal, 0]
        symmetric_frame = vector * vector.T / alpha
        low_row = [symmetric_frame[0, s - 1 - degree]
                   for degree in range(s)]
        columns.append([
            sum(h_series.coeff(T_VAR, output - degree) * low_row[degree]
                for degree in range(s) if output >= degree)
            for output in range(B - s, B)
        ])
    return Matrix(s, s, lambda row, column: columns[column][row])


def actual_schur(s, L):
    B, Q = 2 * L + 1, 2 * L + 1 + s
    order = (2 * s - L + 2) // 2
    u0, v0 = s, B - s
    base = [(u, v) for u in range(B) for v in range(B)
            if u + v < Q and (u, v) < (u0, v0)]
    candidates = [(u0, v0 + offset) for offset in range(order)]
    old_rows = [(q - k, k) for q in range(Q) for k in range(q + 1)]
    current_rows = [(Q - k, k) for k in range(order)]
    return FOLDED.schur_remainder(
        old_rows, current_rows, base, candidates,
        lambda p, k, u, v: FOLDED.gauge_entry(p, k, u, v, -1))


def audit(s, L):
    order = (2 * s - L + 2) // 2
    assert 0 <= order <= s
    terminal = terminal_matrix(s, L)
    reversal = zeros(order)
    for index in range(order):
        reversal[index, order - 1 - index] = 1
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
    print("PASS: minus FACE-1 is the Jacobi southwest minor of the frame")
