"""Exact inverse-displacement and generalized CD audit.

The default path keeps one small exact matrix alive at a time.  It verifies
the parity rank bound, inverse displacement-rank transfer, convolutional
reconstruction, and finite orthogonal-increment sign data.  No finite check is
reported as an all-s theorem.
"""

from __future__ import annotations

import sys
from math import factorial
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from check_t4_h3_signed_sobolev_displacement_audit import (
    centered_normalized_gram,
    rational,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-INVERSE-DISPLACEMENT-GENERALIZED-CD-AUDIT.md"


def parity_block(matrix: fmpq_mat, parity: int) -> fmpq_mat:
    indices = list(range(parity, matrix.nrows(), 2))
    return fmpq_mat([[matrix[i, j] for j in indices] for i in indices])


def lower_shift(matrix: fmpq_mat) -> fmpq_mat:
    size = matrix.nrows()
    zero = rational(0)
    return fmpq_mat(
        [
            [matrix[i - 1, j - 1] if i > 0 and j > 0 else zero
             for j in range(size)]
            for i in range(size)
        ]
    )


def upper_shift(matrix: fmpq_mat) -> fmpq_mat:
    size = matrix.nrows()
    zero = rational(0)
    return fmpq_mat(
        [
            [matrix[i + 1, j + 1] if i + 1 < size and j + 1 < size else zero
             for j in range(size)]
            for i in range(size)
        ]
    )


def shift_vector_down(vector: fmpq_mat, amount: int) -> fmpq_mat:
    size = vector.nrows()
    zero = rational(0)
    return fmpq_mat(
        [[vector[i - amount, 0] if i >= amount else zero] for i in range(size)]
    )


def shift_vector_up(vector: fmpq_mat, amount: int) -> fmpq_mat:
    size = vector.nrows()
    zero = rational(0)
    return fmpq_mat(
        [[vector[i + amount, 0] if i + amount < size else zero] for i in range(size)]
    )


def independent_columns(matrix: fmpq_mat) -> list[int]:
    selected: list[int] = []
    current_rank = 0
    for column in range(matrix.ncols()):
        trial = selected + [column]
        submatrix = fmpq_mat(
            [[matrix[i, j] for j in trial] for i in range(matrix.nrows())]
        )
        rank = submatrix.rank()
        if rank > current_rank:
            selected.append(column)
            current_rank = rank
        if current_rank == matrix.rank():
            break
    return selected


def rank_factorization(matrix: fmpq_mat) -> tuple[fmpq_mat, fmpq_mat]:
    """Return exact U,V with matrix=U*V and U having full column rank."""
    columns = independent_columns(matrix)
    rank = len(columns)
    left = fmpq_mat(
        [[matrix[i, j] for j in columns] for i in range(matrix.nrows())]
    )

    # Independent rows of left give a square coordinate chart.
    rows = independent_columns(left.transpose())
    assert len(rows) == rank
    chart = fmpq_mat([[left[i, j] for j in range(rank)] for i in rows])
    sampled = fmpq_mat(
        [[matrix[i, j] for j in range(matrix.ncols())] for i in rows]
    )
    right = chart.inv() * sampled
    assert left * right == matrix
    return left, right


def reflection_vectors(s: int, parity: int, size: int) -> tuple[fmpq_mat, fmpq_mat]:
    """D_epsilon and E_epsilon in centered divided powers of fixed parity."""
    derivative_order = s - 1
    a = rational(s - 1) / 2
    d = rational(s + 1) / 2
    derivative = []
    evaluation = []
    for index in range(size):
        degree = parity + 2 * index
        derivative.append(
            rational(0)
            if degree < derivative_order
            else 2 * a ** (degree - derivative_order) / factorial(degree - derivative_order)
        )
        evaluation.append(2 * d**degree / factorial(degree))
    return fmpq_mat([[value] for value in derivative]), fmpq_mat(
        [[value] for value in evaluation]
    )


def convolutional_pairing(
    left: fmpq_mat,
    right: fmpq_mat,
    derivative: fmpq_mat,
    evaluation: fmpq_mat,
) -> object:
    """Sum the rank-many generalized Gohberg--Semencul concomitants."""
    size = derivative.nrows()
    total = rational(0)
    for channel in range(left.ncols()):
        x = fmpq_mat([[left[i, channel]] for i in range(size)])
        y = fmpq_mat([[right[channel, i]] for i in range(size)])
        for amount in range(size):
            first = (derivative.transpose() * shift_vector_up(x, amount))[0, 0]
            second = (y.transpose() * shift_vector_down(evaluation, amount))[0, 0]
            total += first * second
    return total


def check_inverse_displacement_cd() -> None:
    for s in range(3, 10):
        gram = centered_normalized_gram(s, s * s // 2)
        for parity in (0, 1):
            block = parity_block(gram, parity)
            forward = block - lower_shift(block)
            inverse = block.inv()
            backward = inverse - upper_shift(inverse)

            # Kailath--Kung--Morf inverse displacement-rank transfer.
            assert forward.rank() == backward.rank()
            assert forward.rank() <= 2 * s

            # Nilpotence gives the exact generalized Gohberg--Semencul sum.
            reconstruction = fmpq_mat(block.nrows(), block.ncols())
            current = backward
            for _ in range(block.nrows()):
                reconstruction += current
                current = upper_shift(current)
            assert reconstruction == inverse

            generators_left, generators_right = rank_factorization(backward)
            assert generators_left.ncols() == backward.rank()
            derivative, evaluation = reflection_vectors(s, parity, block.nrows())
            direct = (derivative.transpose() * inverse * evaluation)[0, 0]
            concomitants = convolutional_pairing(
                generators_left, generators_right, derivative, evaluation
            )
            assert concomitants == direct

            # There is no positive-displacement shortcut: a negative diagonal
            # entry is an exact certificate that backward is not PSD.
            if s >= 4:
                assert any(backward[i, i] < 0 for i in range(block.nrows()))


def jet_matrix(s: int, order: int) -> fmpz_mat:
    return fmpz_mat(
        [
            [
                0
                if h < r
                else factorial(h) // factorial(h - r) * j ** (h - r)
                for j in range(s)
                for r in range(s)
            ]
            for h in range(order)
        ]
    )


def orthogonal_increment_signs(s: int) -> tuple[str, str, str, int | None]:
    order = s * s // 2
    derivative_order = s - 1
    matrix = jet_matrix(s, order)
    gram = matrix * matrix.transpose()
    evaluation_signs = ""
    derivative_signs = ""
    product_signs = ""
    last_negative = None

    def sign(value: object) -> str:
        return "+" if value > 0 else "-" if value < 0 else "0"

    for degree in range(derivative_order, order):
        leading = fmpz_mat(
            [[gram[i, j] for j in range(degree)] for i in range(degree)]
        )
        cross = fmpz_mat([[gram[i, degree]] for i in range(degree)])
        coefficients = -(leading.inv() * fmpq_mat(cross))
        exterior = s**degree + sum(
            coefficients[i, 0] * s**i for i in range(degree)
        )
        endpoint_derivative = (
            factorial(degree)
            // factorial(degree - derivative_order)
            * (s - 1) ** (degree - derivative_order)
            + sum(
                coefficients[i, 0]
                * (factorial(i) // factorial(i - derivative_order))
                * (s - 1) ** (i - derivative_order)
                for i in range(derivative_order, degree)
            )
        )
        product = exterior * endpoint_derivative
        evaluation_signs += sign(exterior)
        derivative_signs += sign(endpoint_derivative)
        product_signs += sign(product)
        if product < 0:
            last_negative = degree
    return evaluation_signs, derivative_signs, product_signs, last_negative


def check_increment_signs(extended: bool) -> None:
    maximum = 10 if extended else 8
    expected = {
        3: ("++", "++", "++", None),
        4: ("+++++", "+++++", "+++++", None),
        5: ("++-+++++", "++++++++", "++-+++++", 6),
        6: ("+-+++++++++++", "+" * 13, "+-+++++++++++", 6),
        7: ("--++---+-+++++++++", "+" * 18, "--++---+-+++++++++", 14),
        8: ("-++--+++-+-++++++++++++++", "+" * 25,
            "-++--+++-+-++++++++++++++", 17),
        9: ("++--++++++++++++++++++++++++++++", "+" * 32,
            "++--++++++++++++++++++++++++++++", 11),
        10: ("+--+++--++++++-----++++++++++++++++++++++", "+" * 41,
             "+--+++--++++++-----++++++++++++++++++++++", 27),
    }
    for s in range(3, maximum + 1):
        result = orthogonal_increment_signs(s)
        assert result == expected[s]
        print(f"s={s} last_negative_increment={result[3]} signs={result[2]}")


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "PARITY_FORWARD_DISPLACEMENT_RANK_AT_MOST_2S:        PROVED",
        "INVERSE_DISPLACEMENT_RANK_AT_MOST_2S:               PROVED",
        "GENERALIZED_CD_CONCOMITANTS_AT_MOST_2S:             PROVED",
        "INVERSE_DISPLACEMENT_POSITIVE_SEMIDEFINITE:         FALSE",
        "EVENTUAL_INCREMENT_POSITIVITY_ALL_S:                OPEN",
        "SIGNED_CD_EXPONENTIAL_LOWER_BOUND:                  OPEN",
    ):
        assert marker in text, marker


def main() -> None:
    extended = "--extended" in sys.argv[1:]
    check_inverse_displacement_cd()
    check_increment_signs(extended)
    check_report_contract()
    print("PASS: inverse displacement generalized-CD audit")
    print(f"EXTENDED_S10={extended}")
    print("SIGNED_CD_EXPONENTIAL_LOWER_BOUND=OPEN")


if __name__ == "__main__":
    main()
