"""Exact checks for the origin-jet monomial-seed extension audit."""

from __future__ import annotations

from functools import reduce
from math import factorial, gcd, prod
from pathlib import Path

import sympy as sp

from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    read_on_kernel,
    saturated_kernel_rows,
    smith_factors,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-JET-MONOMIAL-SEED-EXTENSION-AUDIT.md"


def determinantal_divisor(rows: list[list[int]]) -> int:
    return prod(smith_factors(rows))


def bezout_vector(values: list[int]) -> tuple[int, list[int]]:
    """Return positive gcd and coefficients realizing it."""
    common = 0
    coefficients: list[int] = []
    for value in values:
        if not coefficients:
            common = abs(value)
            coefficients = [1 if value >= 0 else -1]
            continue
        left, right, new_common = sp.gcdex(
            sp.Integer(common), sp.Integer(value)
        )
        left, right, new_common = int(left), int(right), int(new_common)
        if new_common < 0:
            left, right, new_common = -left, -right, -new_common
        coefficients = [left * x for x in coefficients] + [right]
        common = new_common
    assert sum(x * y for x, y in zip(coefficients, values)) == common
    return common, coefficients


def shifted_seed(seed: list[int], A0: int, A: int, B: int, shift: int) -> list[int]:
    result = [0] * ((A + 1) * (B + 1))
    for j in range(B + 1):
        for i in range(A0 + 1):
            result[j * (A + 1) + i + shift] = seed[j * (A0 + 1) + i]
    return result


def seed_packet(A: int, B: int, T: int, q: int) -> tuple[int, int, int, list[int]]:
    A0 = A - q
    assert A0 >= 0 and (A0 + 1) * (B + 1) > T
    old = origin_matrix(A0, B, T)
    kernel = saturated_kernel_rows(old)
    tail = origin_matrix(A0, B, T + 1)[T]
    tail_on_kernel = [sum(x * y for x, y in zip(tail, vector)) for vector in kernel]
    content, coefficients = bezout_vector(tail_on_kernel)
    seed = [
        sum(coefficients[k] * kernel[k][i] for k in range(len(kernel)))
        for i in range(len(kernel[0]))
    ]
    literal_tail = sum(x * y for x, y in zip(tail, seed))
    assert literal_tail == content

    packet = [shifted_seed(seed, A0, A, B, a) for a in range(q)]
    adjacent_rows = origin_matrix(A, B, T + q)[T : T + q]
    adjacent_packet = sp.Matrix(adjacent_rows) * sp.Matrix.hstack(
        *(sp.Matrix(column) for column in packet)
    )
    factor = prod(factorial(T + a) // factorial(T) for a in range(q))
    assert adjacent_packet.det() == content**q * factor
    for row in range(q):
        for column in range(q):
            if row < column:
                assert adjacent_packet[row, column] == 0
            if row == column:
                assert adjacent_packet[row, column] == (
                    content * factorial(T + row) // factorial(T)
                )

    full_kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    induced = read_on_kernel(adjacent_rows, full_kernel)
    smith = smith_factors(induced)
    adjacent_index = prod(smith)
    packet_index = content**q * factor // adjacent_index
    assert content**q * factor == adjacent_index * packet_index
    return content, factor, packet_index, smith


def check_packet_examples() -> None:
    assert seed_packet(4, 2, 4, 2) == (2, 5, 5, [2, 2])
    assert seed_packet(6, 3, 7, 3) == (2, 576, 12, [2, 8, 24])
    assert seed_packet(7, 4, 9, 3) == (24, 1100, 1100, [24, 24, 24])


def check_rank_one_extension() -> None:
    for A0, B, T in ((2, 2, 4), (3, 3, 7), (4, 4, 9)):
        old = sp.Matrix(origin_matrix(A0, B, T))
        enlarged = sp.Matrix(origin_matrix(A0, B, T + 1))
        assert old.rank() == T and enlarged.rank() == T + 1
        tail = enlarged[T, :]
        projector = sp.eye(old.cols) - old.T * (old * old.T).inv() * old
        kappa = (tail * projector * tail.T)[0]
        assert kappa > 0

        delta_old = determinantal_divisor([list(map(int, old.row(i))) for i in range(T)])
        delta_new = determinantal_divisor(
            [list(map(int, enlarged.row(i))) for i in range(T + 1)]
        )
        content = delta_new // delta_old

        # Schur/Christoffel determinant identity.
        assert sp.factor((enlarged * enlarged.T).det() / (old * old.T).det()) == kappa

        # Kernel covolume ratio equals the intrinsic quotient norm.
        covolume_ratio_squared = sp.factor(
            ((old * old.T).det() / delta_old**2)
            / ((enlarged * enlarged.T).det() / delta_new**2)
        )
        assert covolume_ratio_squared == sp.factor(sp.Rational(content**2, 1) / kappa)

        kernel = saturated_kernel_rows([list(map(int, old.row(i))) for i in range(T)])
        values = [sum(int(tail[j]) * vector[j] for j in range(old.cols)) for vector in kernel]
        actual_content, coefficients = bezout_vector(values)
        assert actual_content == content
        seed = sp.Matrix(
            [sum(coefficients[k] * kernel[k][j] for k in range(len(kernel))) for j in range(old.cols)]
        )
        orthogonal = content * projector * tail.T / kappa
        difference = seed - orthogonal
        assert old * difference == sp.zeros(T, 1)
        assert (tail * difference)[0] == 0
        assert sp.factor((orthogonal.T * difference)[0]) == 0
        assert sp.factor((seed.T * seed)[0]) == sp.factor(
            sp.Rational(content**2, 1) / kappa + (difference.T * difference)[0]
        )


def check_plateau_extension_alignment() -> None:
    A, B, T, q = 3, 4, 8, 3
    contents = []
    for level in range(T, T + q):
        old = origin_matrix(A, B, level)
        enlarged = origin_matrix(A, B, level + 1)
        contents.append(determinantal_divisor(enlarged) // determinantal_divisor(old))
    assert contents == [16, 48, 48]
    endpoints = [
        T + offset
        for offset in range(q - 1)
        if contents[offset] != contents[offset + 1]
    ] + [T + q - 1]
    assert endpoints == [8, 10]

    # The same Pythagorean extension formula applies at every plateau end
    # in the full coefficient box, with a_s=g_s.
    for level in endpoints:
        old = sp.Matrix(origin_matrix(A, B, level))
        enlarged = sp.Matrix(origin_matrix(A, B, level + 1))
        tail = enlarged[level, :]
        projector = sp.eye(old.cols) - old.T * (old * old.T).inv() * old
        kappa = (tail * projector * tail.T)[0]
        old_delta = determinantal_divisor(origin_matrix(A, B, level))
        new_delta = determinantal_divisor(origin_matrix(A, B, level + 1))
        graded_content = new_delta // old_delta
        assert graded_content == contents[level - T]
        assert sp.factor(
            (enlarged * enlarged.T).det() / (old * old.T).det()
        ) == kappa


def check_active_exponents() -> None:
    q = sp.Rational(3, 5)
    T = sp.Rational(27, 20)
    main = 2 * q
    error = 3 * q - T
    per_direction = main - q
    assert main == sp.Rational(6, 5)
    assert error == sp.Rational(9, 20)
    assert per_direction == sp.Rational(3, 5)
    assert main > 1 and per_direction < 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "MONOMIAL_SEED_GIVES_Q_RATIONAL_DIRECTIONS:          PROVED",
        "MONOMIAL_ORBIT_ADDED_COEFFICIENT_HEIGHT:            ZERO",
        "EXACT_PACKET_INDEX_FORMULA:                         PROVED",
        "SEED_NORM_PYTHAGOREAN_EXTENSION_FORMULA:            PROVED",
        "ACTIVE_SHORT_PRIMITIVE_SEED:                        OPEN",
        "MONOMIAL_PACKET_ALWAYS_PRIMITIVE:                   FALSE",
        "PLATEAU_SEED_EXTENSION_FORMULA:                     PROVED",
        "SHORT_GRADED_CONTENT_GENERATORS:                    OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_packet_examples()
    check_rank_one_extension()
    check_plateau_extension_alignment()
    check_active_exponents()
    check_report_contract()
    print("T4_ORIGIN_JET_MONOMIAL_SEED_EXTENSION=PASS")
    print("ACTIVE_SHORT_PRIMITIVE_SEED=OPEN")
    print("SCHANUEL_PROVED=FALSE")
