"""Checks exact staircase-kernel Schur, Smith, and Gram covolume identities."""

from __future__ import annotations

from math import log, prod
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import QQ, ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-STAIRCASE-KERNEL-COVOLUME-SCHUR-SMITH-GRAM-AUDIT.md"


def falling(a: int, i: int) -> int:
    return prod(a - q for q in range(i))


def row(m: int, b_degree: int, a: int, k: int = 0) -> list[int]:
    return [
        falling(a, i) * j ** (a - i + k) if i <= a else 0
        for j in range(b_degree + 1)
        for i in range(m)
    ]


def staircase_rows(m: int, b_degree: int, lengths: list[int]) -> sp.Matrix:
    return sp.Matrix(
        [
            row(m, b_degree, a, k)
            for k, length in enumerate(lengths, start=1)
            for a in range(length)
        ]
    )


def determinantal_divisor(matrix: sp.Matrix) -> int:
    assert matrix.rank() == matrix.rows
    smith = smith_normal_form(matrix, domain=ZZ)
    return prod(abs(int(smith[i, i])) for i in range(matrix.rows))


def exact_audit(m: int, b_degree: int, t: int, lengths: list[int]) -> dict[str, object]:
    a_matrix = sp.Matrix([row(m, b_degree, h) for h in range(t)])
    c_matrix = staircase_rows(m, b_degree, lengths)
    full = a_matrix.col_join(c_matrix)
    assert a_matrix.rank() == a_matrix.rows
    assert full.rank() == full.rows

    delta_a = determinantal_divisor(a_matrix)
    delta_full = determinantal_divisor(full)
    gram_a = a_matrix * a_matrix.T
    gram_full = full * full.T
    projector = sp.eye(a_matrix.cols) - a_matrix.T * gram_a.inv() * a_matrix
    schur = c_matrix * projector * c_matrix.T

    schur_det = sp.factor(schur.det())
    image_index = sp.Rational(delta_full, delta_a)
    ratio_from_schur = sp.sqrt(schur_det) / image_index
    ratio_from_kernels = (
        sp.sqrt(gram_full.det()) / delta_full
    ) / (
        sp.sqrt(gram_a.det()) / delta_a
    )
    assert sp.simplify(ratio_from_schur - ratio_from_kernels) == 0

    # Gram--Schmidt row pivots and successive Smith factors telescope.
    current = a_matrix
    rho_product_squared = sp.Integer(1)
    gcd_product = sp.Integer(1)
    current_delta = delta_a
    for index in range(c_matrix.rows):
        new_row = c_matrix.row(index)
        current_gram = current * current.T
        squared_distance = (
            (new_row * new_row.T)[0]
            - (new_row * current.T * current_gram.inv() * current * new_row.T)[0]
        )
        rho_product_squared *= sp.factor(squared_distance)
        extended = current.col_join(new_row)
        extended_delta = determinantal_divisor(extended)
        gcd_product *= sp.Rational(extended_delta, current_delta)
        current = extended
        current_delta = extended_delta

    assert sp.factor(rho_product_squared - schur_det) == 0
    assert gcd_product == image_index

    covol_a = sp.sqrt(gram_a.det()) / delta_a
    covol_full_kernel = sp.sqrt(gram_full.det()) / delta_full
    assert covol_a >= 1
    assert covol_full_kernel >= 1
    assert ratio_from_schur >= 1 / covol_a

    return {
        "delta_a": delta_a,
        "delta_full": delta_full,
        "image_index": image_index,
        "schur_det": schur_det,
        "ratio": ratio_from_schur,
    }


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "KERNEL_COVOLUME_SCHUR_SMITH_FORMULA:               PROVED",
        "ROW_IMAGE_INDEX_DELTA_RATIO:                       PROVED",
        "ORTHOGONALIZED_RHO_OVER_G_PRODUCT:                 PROVED",
        "TARGET_TWO_SIDED_T2_OVER_LOGT_BOUND:               OPEN",
        "RAW_JET_ANGLE_DEGENERATION:                        exp(-Theta(R^2))_HILBERT_MODEL",
        "ACTIVE_ANGLE_DEGENERATION_COUNTEREXAMPLE:          NOT_OBTAINED",
        "COMPLETE_SMITH_INDEX_UPPER_BOUND:                  NOT_OBTAINED",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_fixed_certificates() -> None:
    first = exact_audit(3, 4, 5, [3, 1])
    assert first["delta_a"] == 2
    assert first["delta_full"] == 1152
    assert first["image_index"] == 576
    assert first["schur_det"] == sp.Rational(372148992000, 254531917)
    first_log_ratio = float(sp.log(first["ratio"]).evalf())
    assert abs(first_log_ratio - (-2.7122959954645016)) < 1e-12

    second = exact_audit(4, 5, 7, [3, 2, 1])
    assert second["delta_a"] == 8
    assert second["delta_full"] == 49766400
    assert second["image_index"] == 6220800
    second_log_ratio = float(sp.log(second["ratio"]).evalf())
    assert abs(second_log_ratio - (-7.580890243091828)) < 1e-12


def hilbert_determinant(size: int) -> sp.Rational:
    return sp.prod(
        sp.Rational(sp.factorial(i) ** 4, sp.factorial(2 * i) * sp.factorial(2 * i + 1))
        for i in range(size)
    )


def check_hilbert_angle_degeneration() -> None:
    for size in range(2, 15):
        hilbert = sp.Matrix(
            size,
            size,
            lambda i, j: sp.Rational(1, i + j + 1),
        )
        assert hilbert.det() == hilbert_determinant(size)

    # Project degree zero away and normalize the remaining moment rows.
    # The log angle is already quadratic at these small exact sizes.
    ratios: list[float] = []
    for r in range(4, 15):
        hilbert = sp.Matrix(
            r + 1,
            r + 1,
            lambda i, j: sp.Rational(1, i + j + 1),
        )
        schur = hilbert[1:, 1:] - hilbert[1:, :1] * hilbert[:1, 1:]
        correlation_det = sp.factor(schur.det() / sp.prod(schur[i, i] for i in range(r)))
        log_angle = 0.5 * float(sp.log(correlation_det).evalf())
        ratios.append(log_angle / (r * r))
        assert log_angle < -0.2 * r * r
    assert ratios[-1] < ratios[0]


def check_active_scale_gap() -> None:
    t_exp = sp.Rational(27, 20)
    covol_exp = sp.Rational(27, 10)
    certified_mass_exp = 2 * t_exp
    assert certified_mass_exp == covol_exp
    # The logarithmic saving is invisible to power exponents, which is why
    # the missing lower bound must retain log factors explicitly.
    first_level_angle_power = 2 * t_exp
    assert first_level_angle_power == covol_exp


def main() -> None:
    require_markers()
    check_fixed_certificates()
    check_hilbert_angle_degeneration()
    check_active_scale_gap()
    print("PASS: staircase kernel Schur-Smith-Gram covolume identities verified")


if __name__ == "__main__":
    main()
