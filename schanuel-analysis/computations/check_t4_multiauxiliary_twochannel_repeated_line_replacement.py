#!/usr/bin/env python3
"""Low-memory checks for the multi-auxiliary two-channel replacement audit."""

from __future__ import annotations

from math import comb
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MULTIAUXILIARY-TWOCHANNEL-REPEATED-LINE-REPLACEMENT-AUDIT.md"
Q_STAR = sp.Rational(
    1056932793185676481130030305204977552183871340468103821732692812658785182573475918537533434006633772323444,
    8303765625,
)
DELTA_STAR = sp.Integer(92870746128082648078624681843378474556399010528)


def valuation(value: int | sp.Integer, prime: int) -> int:
    value = abs(int(value))
    exponent = 0
    while value and value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def hasse_multiply_x_power(size: int, power: int, point: int) -> sp.Matrix:
    return sp.Matrix(
        size,
        size,
        lambda row, column: (
            comb(power, row - column) * point ** (power - row + column)
            if column <= row and row - column <= power
            else 0
        ),
    )


def adaptive_minor_does_not_force_prescribed_minor() -> None:
    rank = 2
    size = 2 * rank
    ambient = 2 * size
    sampling = sp.eye(ambient)
    # The short frame is supported entirely on the last prescribed block.
    frame = sp.zeros(ambient, size)
    frame[size:, :] = sp.eye(size)
    assert frame.rank() == size
    assert (sampling * frame).rank() == size
    adaptive = (sampling * frame)[size:, :]
    prescribed = (sampling * frame)[:size, :]
    assert adaptive.det() == 1
    assert prescribed == sp.zeros(size, size)


def short_space_can_lie_in_deep_filtration() -> None:
    rank = 3
    # Lambda_T=Q^9 and Lambda_(T+r) is the last six coordinates.  It contains
    # many independent short columns but has zero image in the clean quotient.
    ambient = 9
    deep_basis = sp.eye(ambient)[:, rank:]
    clean_projection = sp.eye(ambient)[:rank, :]
    assert deep_basis.rank() == ambient - rank
    assert clean_projection * deep_basis == sp.zeros(rank, ambient - rank)
    assert clean_projection.rank() == rank


def conditional_two_channel_consumer() -> None:
    rank = 2
    size = 2 * rank
    point = 11
    contact = 7

    boundary = sp.Matrix([[1, 2], [3, 5]])
    clean = sp.Matrix([[2, 1], [1, 1]])
    cross = sp.Matrix([[4, 1], [2, 3]])
    integral_frame = boundary.row_join(cross).col_join(
        sp.zeros(rank, rank).row_join(clean)
    )
    assert integral_frame.det() == boundary.det() * clean.det()
    assert valuation(integral_frame.det(), point) == 0

    deep_power = hasse_multiply_x_power(rank, contact, point)
    clean_power = hasse_multiply_x_power(rank, contact - rank, point)
    assert deep_power.det() == point ** (rank * contact)
    assert clean_power.det() == point ** (rank * (contact - rank))

    finite_frame = sp.diag(deep_power, clean_power) * integral_frame
    expected_depth = 2 * rank * contact - rank**2
    assert valuation(finite_frame.det(), point) == expected_depth

    # Every integral full-rank frame is accepted by the repeated actual-line
    # determinant consumer.  These are the exact pullback and bottom formulas.
    integral_gram = finite_frame.T * finite_frame
    assert integral_gram.det() == finite_frame.det() ** 2
    # Scalar multiplication by the actual positive q_* on a size-by-size
    # Gram contributes q_*^size; avoid expanding that huge rational matrix.
    assert Q_STAR > 0
    pullback_determinant = Q_STAR**size * integral_gram.det()
    assert pullback_determinant == Q_STAR**size * finite_frame.det() ** 2
    bottom = DELTA_STAR * finite_frame
    assert bottom.det() == DELTA_STAR**size * finite_frame.det()
    assert finite_frame.rank() == size


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "RAW MULTIAUXILIARY INDEPENDENT ROY-SMALL FRAME:       PROVED",
        "PRESCRIBED TWO-CHANNEL HASSE MINOR:                  NOT PROVED",
        "CONDITIONAL A_fin DEPTH 2rT-r^2:                     PROVED",
        "CONDITIONAL ACTUAL REPEATED-T2-LINE CONSUMER:        PROVED",
        "DIRECT REPLACEMENT FROM EXISTING THEOREMS:           FALSE",
        "PrescribedTwoChannelMultiAuxiliaryRoyFrame(N,p,r)",
        "SCHANUEL PROVED:                                     FALSE",
    ):
        assert anchor in text, anchor


def main() -> None:
    adaptive_minor_does_not_force_prescribed_minor()
    short_space_can_lie_in_deep_filtration()
    conditional_two_channel_consumer()
    report_contract()
    print("adaptive Roy minor does not force prescribed Hasse minor: PASS")
    print("short frame may have zero clean-quotient rank: PASS")
    print("conditional selected-prime depth 2rT-r^2: PASS")
    print("conditional repeated actual-T2-line consumer: PASS")
    print("MULTIAUXILIARY_DIRECT_DERIVATIVE_ORBIT_REPLACEMENT=FALSE")
    print("MINIMAL_NEW_THEOREM=PrescribedTwoChannelMultiAuxiliaryRoyFrame")


if __name__ == "__main__":
    main()
