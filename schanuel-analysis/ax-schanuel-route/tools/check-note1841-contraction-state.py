#!/usr/bin/env python3
"""Exact contraction-state audits for Note 1841."""

import importlib.util
from pathlib import Path

from flint import fmpz_mat
from sympy import Matrix


TOOLS = Path(__file__).resolve().parent


def load_module(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, TOOLS / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


FERRERS = load_module("check-carry-lift-ferrers-hall.py", "note1838_ferrers")
BOCKSTEIN = load_module(
    "check-note1838-residual-bockstein-recurrence.py", "note1840_bockstein"
)


def ferrers_matrix(partition: tuple[int, ...]) -> tuple[list[tuple[int, int]], list[list[int]]]:
    shape = FERRERS.ferrers_shape(partition)
    matrix = [
        [FERRERS.normalized_entry(n, i, j) for i, j in shape]
        for n in range(len(shape))
    ]
    return shape, matrix


def v_p_rational(value, prime: int) -> int:
    numerator, denominator = int(value.p), int(value.q)
    return BOCKSTEIN.valuation(numerator, prime) - BOCKSTEIN.valuation(
        denominator, prime
    )


def contraction(A: Matrix, rank: int) -> tuple[Matrix, Matrix, Matrix]:
    """Return the corrected columns Q, Schur rows P, and P*A*Q.

    This routine is used only when the leading rank-by-rank block is a
    p-adic unit.  Q and P retain the labelled column combinations and row
    functionals which a kernel/cokernel-only state would discard.
    """
    B = A[:rank, :rank]
    C = A[:rank, rank:]
    D = A[rank:, :rank]
    Q = (-B.inv() * C).col_join(Matrix.eye(A.cols - rank))
    P = (-D * B.inv()).row_join(Matrix.eye(A.rows - rank))
    S = P * A * Q
    assert S == A[rank:, rank:] - D * B.inv() * C
    return Q, P, S


def audit_small_ferrers_depth_three() -> None:
    # Exhaustively certify that no smaller Ferrers shape has a Smith exponent
    # greater than one at p=3.
    for size in range(1, 6):
        for partition in FERRERS.partitions(size):
            _, smaller = ferrers_matrix(partition)
            smith = fmpz_mat(smaller).snf()
            exponents = [
                BOCKSTEIN.valuation(int(smith[i, i]), 3) for i in range(size)
            ]
            assert max(exponents, default=0) <= 1

    shape, rows = ferrers_matrix((3, 1, 1, 1))
    assert shape == [(0, 0), (0, 1), (0, 2), (1, 0), (2, 0), (3, 0)]
    expected = [
        [1, 0, 0, 0, 0, 0],
        [0, 1, 0, 2, 0, 0],
        [0, 1, 1, 4, 4, 0],
        [0, 2, 3, 8, 24, 8],
        [0, 6, 11, 16, 112, 96],
        [0, 24, 50, 32, 480, 800],
    ]
    assert rows == expected
    assert int(fmpz_mat(rows).det()) == 6912
    assert BOCKSTEIN.smith_profile(rows, 3) == [5, 0, 0, 1]
    assert BOCKSTEIN.residual_profile(rows, 3, 6)[:4] == [5, 0, 0, 1]

    A = Matrix(rows)
    Q, P, S = contraction(A, 5)
    assert S == Matrix([[Matrix([[432]])[0] / 5]])
    assert v_p_rational(S[0, 0], 3) == 3
    assert list(Q) == [0, -Matrix([[76]])[0] / 5, -Matrix([[88]])[0] / 5,
                       Matrix([[38]])[0] / 5, Matrix([[3]])[0] / 5, 1]
    assert list(P) == [0, Matrix([[48]])[0] / 5, -Matrix([[212]])[0] / 5,
                       Matrix([[178]])[0] / 5, -Matrix([[52]])[0] / 5, 1]

    # The three scalar pages are 144/5, 48/5, 16/5.
    pages = [S[0, 0] / 3]
    pages.extend([pages[-1] / 3, pages[-1] / 9])
    assert pages == [Matrix([[144]])[0] / 5, Matrix([[48]])[0] / 5,
                     Matrix([[16]])[0] / 5]
    assert [v_p_rational(value, 3) for value in pages] == [2, 1, 0]


def audit_kernel_cokernel_state_is_not_closed() -> None:
    # Modulo 3, the lower-right entry is the sole unit direction.  Merely
    # restricting A to the displayed left kernel and right kernel gives -9;
    # after division this predicts exponent 2.  The unit direction feeds back
    # through the Schur term and changes -9 to 27, giving exponent 3.
    A = Matrix([[-9, -6], [-6, -1]])
    naive = A[0, 0]
    schur = A[0, 0] - A[0, 1] * A[1, 1] ** -1 * A[1, 0]
    assert naive == -9
    assert schur == 27
    smith = fmpz_mat([[-9, -6], [-6, -1]]).snf()
    assert [BOCKSTEIN.valuation(int(smith[i, i]), 3) for i in range(2)] == [0, 3]
    assert BOCKSTEIN.valuation(naive, 3) == 2
    assert BOCKSTEIN.valuation(int(schur), 3) == 3


def audit_no_bounded_initial_jet_closes() -> None:
    # For every checked h these matrices have identical reduction modulo 3^h,
    # identical entrywise valuations and identical full unit support, but their
    # last Smith exponents are h and h+1.  The symbolic calculation is the same
    # for every h; the loop makes accidental off-by-one conventions visible.
    for h in range(1, 9):
        first = [[1, 1], [1, 1 + 3**h]]
        second = [[1, 1], [1, 1 + 3 ** (h + 1)]]
        modulus = 3**h
        assert [[x % modulus for x in row] for row in first] == [
            [x % modulus for x in row] for row in second
        ]
        assert all(BOCKSTEIN.valuation(x, 3) == 0 for row in first for x in row)
        assert all(BOCKSTEIN.valuation(x, 3) == 0 for row in second for x in row)
        for rows, expected in ((first, h), (second, h + 1)):
            smith = fmpz_mat(rows).snf()
            exponents = [
                BOCKSTEIN.valuation(int(smith[i, i]), 3) for i in range(2)
            ]
            assert exponents == [0, expected]
            _, _, S = contraction(Matrix(rows), 1)
            assert S == Matrix([[3**expected]])


def main() -> None:
    audit_small_ferrers_depth_three()
    audit_kernel_cokernel_state_is_not_closed()
    audit_no_bounded_initial_jet_closes()
    print(
        "PASS: corrected-column/Schur-row contraction is closed; the p=3 "
        "six-cell Ferrers shape has depth three, while kernel-cokernel and "
        "every bounded initial-jet label lose necessary Schur data"
    )


if __name__ == "__main__":
    main()
