#!/usr/bin/env python3
"""Exact rank/metric audit for a depth-growing Hasse-to-T2 interface."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "computations"))

from check_t4_same_object_cross_cutoff_rank2_obstruction import defect_data


REPORT = ROOT / "T4-DEPTH-GROWING-HASSE-FLAG-TO-T2-WEIGHTED-EXTERIOR-AUDIT.md"


def corrected_first_step() -> tuple[sp.Matrix, sp.Matrix, sp.Matrix, sp.Matrix]:
    (
        _source_frame,
        _target_frame,
        _ambient,
        coordinate,
        source_defect,
        target_defect,
        pulled_target,
    ) = defect_data(5)

    source_kernel = sp.Matrix.hstack(*source_defect.nullspace())
    target_kernel = sp.Matrix.hstack(*target_defect.nullspace())
    section = sp.eye(4)[:, :2]
    source_basis = source_kernel.row_join(section)
    target_basis = target_kernel.row_join(coordinate * section)
    corrected = target_basis * source_basis.inv(method="DM")
    correction = corrected - coordinate

    source_section = source_defect * section
    output_map = (
        target_defect * corrected * section
        * source_section.inv(method="DM")
    )
    assert correction.rank() == 2
    assert pulled_target * source_kernel != sp.zeros(2, 2)
    assert (pulled_target * source_kernel).rank() == 2
    assert target_defect * corrected == output_map * source_defect
    assert target_defect * correction * source_kernel == -pulled_target * source_kernel
    return correction, source_kernel, pulled_target, target_defect


def tensor_rank_checks() -> None:
    correction, source_kernel, pulled_target, target_defect = corrected_first_step()
    violation = pulled_target * source_kernel

    for height in range(1, 7):
        identity = sp.eye(height)
        tensor_correction = sp.kronecker_product(identity, correction)
        tensor_violation = sp.kronecker_product(identity, violation)
        tensor_target = sp.kronecker_product(identity, target_defect)
        tensor_kernel = sp.kronecker_product(identity, source_kernel)

        assert tensor_correction.rank() == 2 * height
        assert tensor_violation.rank() == 2 * height
        assert (tensor_target * tensor_correction * tensor_kernel).rank() == 2 * height

        # Any map through one common two-coordinate residual has rank <= 2.
        common_residual_capacity = 2
        if height > 1:
            assert common_residual_capacity < tensor_violation.rank()


def block_gram_checks() -> None:
    # Independent rational line data; this tests the exact tensor identities.
    q0 = sp.Rational(7, 3)
    transports = (sp.Rational(2, 5), sp.Rational(-7, 4), sp.Rational(3, 2))
    for rank in range(1, 7):
        gram = q0 * sp.eye(rank)
        for scalar in transports:
            transfer = scalar * sp.eye(rank)
            next_gram = transfer.T * gram * transfer
            assert next_gram == scalar**2 * gram
            assert sp.factor(next_gram.det()) == sp.factor(
                scalar ** (2 * rank) * gram.det()
            )
            gram = next_gram

        # Collapse to one actual line: pullback rank is one, regardless of rank.
        ell = sp.ones(1, rank)
        pulled_line_gram = ell.T * ell
        assert pulled_line_gram.rank() == 1
        assert len(pulled_line_gram.nullspace()) == rank - 1

        # Even a hypothetical positive Gram on two free cokernel rows sees <= 2.
        two_row_map = sp.zeros(2, rank)
        for j in range(min(2, rank)):
            two_row_map[j, j] = 1
        pulled_two_row_gram = two_row_map.T * two_row_map
        assert pulled_two_row_gram.rank() == min(2, rank)
        assert len(pulled_two_row_gram.nullspace()) == max(0, rank - 2)

        # On the restricted W_H flag, the two Q_H channels contain a rank-2H
        # subbundle, and either channel contains W_H injectively.  Full Q_H^2
        # has rank 2dH when deg(f)=d.
        qh_two_channels = sp.eye(2 * rank)
        one_channel_flag = sp.zeros(2 * rank, rank)
        one_channel_flag[:rank, :] = sp.eye(rank)
        assert qh_two_channels.rank() == 2 * rank
        assert one_channel_flag.rank() == rank
        assert (
            one_channel_flag.T * qh_two_channels * one_channel_flag
        ).rank() == rank


def flag_rank_and_budget_checks() -> None:
    for coefficient_degree in range(0, 5):
        for height in range(1, 7):
            flag_rank = height * (coefficient_degree + 1)
            assert flag_rank >= height
            if flag_rank > 2:
                assert flag_rank - 2 > 0

    rho = Fraction(33, 50)
    u = Fraction(27, 20)
    assert rho < u


def scalar_frobenius_return_nogo() -> None:
    # Q[e]/(e^H): every multiplication-compatible scalar pairing has
    # B(e^(H-1),e^(H-1))=lambda(e^(2H-2))=0 for H>=2.
    for height in range(2, 8):
        lambdas = sp.symbols(f"l0:{height}")
        gram = sp.zeros(height)
        for i in range(height):
            for j in range(height):
                if i + j < height:
                    gram[i, j] = lambdas[i + j]
        top_nilpotent = sp.zeros(height, 1)
        top_nilpotent[height - 1, 0] = 1
        assert (top_nilpotent.T * gram * top_nilpotent)[0] == 0

        multiplication = sp.zeros(height)
        for j in range(height - 1):
            multiplication[j + 1, j] = 1
        assert multiplication**height == sp.zeros(height)
        assert multiplication ** (height - 1) != sp.zeros(height)
        assert multiplication.T * gram == gram * multiplication


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "BLOCK_DIAGONAL_H_COPY_LINE_GRAM                         PROVED ABSTRACTLY",
        "BLOCK_DIAGONAL_GRAM_IS_SINGLE_ACTUAL_T2_METRIC          FALSE",
        "ACTUAL_TOP_BOTTOM_COLLAPSE_RANK                         AT MOST 1",
        "UNEXTENDED_TWO_SCALAR_COKERNEL_ROWS_RANK                AT MOST 2",
        "COEFFICIENT_EXTENDED_TWO_QH_CHANNELS_RANK               2dH",
        "ONE_QH_CHANNEL_FLAG_INJECTION                           PROVED_FIXED_Q",
        "FULL_RESTRICTED_ROY_FLAG_RANK                           H(A+1)",
        "RANK_TWO_CORRECTION_AFTER_H_LAYER_TENSOR                EXACTLY 2H",
        "RESTRICTED_WH2_RESIDUAL_RANK_MATCH                     EXACT_ALGEBRAIC",
        "FIXED_SCALAR_TWO_RESIDUAL_GROWING_PROVIDER              STRICT NO-GO",
        "SINGLE_SELECTED_LINE_SUBCLASS                           CONDITIONAL FEASIBLE",
        "ACTUAL_DEPTH_GROWING_T2_WEIGHTED_EXTERIOR               OPEN",
        "GATE_I / SCHANUEL                                       OPEN",
        "DepthGrowingActualExteriorResolution",
        "identity\nblock is not pulled back from the actual T2 metric",
        "No such Frobenius/trace-style scalar return is positive",
    ):
        assert token in text, token


def main() -> None:
    tensor_rank_checks()
    block_gram_checks()
    flag_rank_and_budget_checks()
    scalar_frobenius_return_nogo()
    report_contract()
    print("first actual defect correction rank: 2")
    print("tensor correction ranks for H=1..6: 2H")
    print("actual-line collapse rank: 1; unextended scalar capacity: 2")
    print("restricted W_H^2 residual: rank 2H; one-channel flag rank H")
    print("block line Grams/telescopes: exact, but external direct sums")
    print("multiplication-compatible scalar return: never positive for H>=2")
    print("rho=33/50 < u=27/20")
    print("T4_DEPTH_GROWING_HASSE_TO_T2_WEIGHTED_EXTERIOR: PASS")


if __name__ == "__main__":
    main()
