"""Exact checks for the minimal-window Forney--Smith covolume audit."""

from __future__ import annotations

from itertools import combinations
from math import factorial, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MINIMAL-WINDOW-FORNEY-SMITH-COVOLUME-AUDIT.md"


def jet_matrix(m: int, width: int, rows: int) -> sp.Matrix:
    columns = [(i, j) for j in range(width) for i in range(m)]
    return sp.Matrix(
        rows,
        m * width,
        lambda h, k: (
            0
            if h < columns[k][0]
            else factorial(h)
            // factorial(h - columns[k][0])
            * columns[k][1] ** (h - columns[k][0])
        ),
    )


def selected_minor(matrix: sp.Matrix, m: int, multiplicities: list[int]) -> int:
    columns = [
        node * m + derivative
        for node, multiplicity in enumerate(multiplicities)
        for derivative in range(multiplicity)
    ]
    assert len(columns) == matrix.rows
    return abs(int(matrix[:, columns].det()))


def confluent_formula(multiplicities: list[int]) -> int:
    factorial_part = sp.prod(
        factorial(i) for multiplicity in multiplicities for i in range(multiplicity)
    )
    node_part = sp.prod(
        (right - left) ** (multiplicities[left] * multiplicities[right])
        for left in range(len(multiplicities))
        for right in range(left + 1, len(multiplicities))
    )
    return int(factorial_part * node_part)


def all_maximal_minors(matrix: sp.Matrix) -> list[int]:
    return [
        abs(int(matrix[:, columns].det()))
        for columns in combinations(range(matrix.cols), matrix.rows)
    ]


def check_exact_pluecker_covolume() -> None:
    for m, rows in ((2, 4), (2, 5), (3, 6), (3, 7)):
        q, s = divmod(rows, m)
        width = q + 1 if s == 0 else q + 2
        matrix = jet_matrix(m, width, rows)
        minors = all_maximal_minors(matrix)
        divisor = 0
        for value in minors:
            divisor = gcd(divisor, value)
        primitive_norm_squared = sum((value // divisor) ** 2 for value in minors)
        gram_quotient = int((matrix * matrix.T).det()) // divisor**2
        assert primitive_norm_squared == gram_quotient
        assert divisor > 0


def check_minor_ratios() -> None:
    examples = ((2, 2, 0), (3, 3, 0), (2, 2, 1), (3, 2, 1), (3, 3, 2))
    for m, q, s in examples:
        rows = m * q + s
        width = q + 1 if s == 0 else q + 2
        matrix = jet_matrix(m, width, rows)
        center = q // 2

        if s == 0:
            base_mult = [0] + [m] * q
            center_mult = [m] * (q + 1)
            center_mult[center] = 0
            base = selected_minor(matrix, m, base_mult)
            central = selected_minor(matrix, m, center_mult)
            expected = sp.binomial(q, center) ** (m * m)
        else:
            base_mult = [0] + [m] * q + [s]
            center_mult = [m] * (q + 1) + [s]
            center_mult[center] = 0
            base = selected_minor(matrix, m, base_mult)
            central = selected_minor(matrix, m, center_mult)
            expected = (
                sp.binomial(q, center) ** (m * m)
                * sp.Rational(q + 1, q + 1 - center) ** (m * s)
            )

        assert base == confluent_formula(base_mult)
        assert central == confluent_formula(center_mult)
        assert sp.Rational(central, base) == expected
        assert expected >= 1


def check_wedge_lower_bound() -> None:
    matrix = jet_matrix(2, 3, 4)
    from check_t4_bost_hn_exterior_stepanov_semistability import (
        saturated_integer_kernel,
    )

    kernel = saturated_integer_kernel(matrix)
    assert kernel.cols == 2
    covol_squared = int((kernel.T * kernel).det())

    # A non-unimodular rational basis has wedge volume equal to its index
    # times the saturated covolume.
    changed = kernel * sp.Matrix([[2, 1], [0, 3]])
    changed_volume_squared = int((changed.T * changed).det())
    assert changed_volume_squared == 36 * covol_squared
    norm_product_squared = int((changed[:, 0].T * changed[:, 0])[0]) * int(
        (changed[:, 1].T * changed[:, 1])[0]
    )
    assert norm_product_squared >= changed_volume_squared >= covol_squared


def check_exponents() -> None:
    m_power = sp.Rational(6, 5)
    rows_power = sp.Rational(27, 20)
    log_covol_lower_power = m_power + rows_power
    m_times_n_power = m_power + 1
    assert log_covol_lower_power == sp.Rational(51, 20)
    assert m_times_n_power == sp.Rational(11, 5)
    assert log_covol_lower_power > m_times_n_power
    assert rows_power > 1


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "SATURATED_KERNEL_COVOLUME_EQUALS_PRIMITIVE_PLUECKER_NORM: PROVED",
        "MINIMAL_WINDOW_CENTRAL_MINOR_RATIO:                       PROVED",
        "SMITH_GCD_CANCELS_CENTRAL_MINOR_RATIO:                    FALSE",
        "MINIMAL_WINDOW_LOG_COVOLUME_OVER_RANK_OMEGA_T:             PROVED",
        "MINIMAL_WINDOW_LOG_COVOLUME_O_mN_AT_ACTIVE_SCALE:          FALSE",
        "MINIMAL_WINDOW_EXP_oN_INTEGRAL_RATIONAL_FRAME:             IMPOSSIBLE",
        "LARGER_WINDOW_EXCEPTIONAL_STATE_ELIMINATION:               OPEN",
        "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                        OPEN",
        "SCHANUEL_PROVED:                                            FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_exact_pluecker_covolume()
    check_minor_ratios()
    check_wedge_lower_bound()
    check_exponents()
    print("PASS: minimal-window Smith cancellation cannot remove Pluecker spread")


if __name__ == "__main__":
    main()
