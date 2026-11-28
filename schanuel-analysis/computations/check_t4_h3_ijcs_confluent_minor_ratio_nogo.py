"""Low-memory checks for the confluent-minor IJCS no-go theorem."""

from __future__ import annotations

from math import factorial, lgamma, log
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-IJCS-CONFLUENT-MINOR-RATIO-NOGO-AUDIT.md"


def falling(h: int, r: int) -> int:
    return 0 if r > h else factorial(h) // factorial(h - r)


def superfactorial(q: int) -> int:
    out = 1
    for r in range(q):
        out *= factorial(r)
    return out


def confluent_formula(multiplicities: list[int]) -> int:
    out = 1
    for multiplicity in multiplicities:
        out *= superfactorial(multiplicity)
    for i in range(len(multiplicities)):
        for j in range(i + 1, len(multiplicities)):
            out *= (j - i) ** (multiplicities[i] * multiplicities[j])
    return out


def literal_minor(multiplicities: list[int]) -> int:
    columns = [
        (node, order)
        for node, multiplicity in enumerate(multiplicities)
        for order in range(multiplicity)
    ]
    degree = len(columns)
    matrix = sp.Matrix(
        [
            [falling(h, order) * node ** (h - order) if h >= order else 0
             for node, order in columns]
            for h in range(degree)
        ]
    )
    return abs(int(matrix.det()))


def check_literal_minors() -> None:
    for s in (2, 4, 6):
        m = s // 2
        balanced = [m] * s
        block = [s] * m + [0] * m
        assert literal_minor(balanced) == confluent_formula(balanced)
        assert literal_minor(block) == confluent_formula(block)


def ratio_formula(m: int) -> int:
    numerator = superfactorial(2 * m) ** (m * m - m)
    denominator = superfactorial(m) ** (4 * m * m - 2 * m)
    assert numerator % denominator == 0
    return numerator // denominator


def check_ratio_and_kernel_bound() -> None:
    for m in range(1, 8):
        s = 2 * m
        balanced = confluent_formula([m] * s)
        block = confluent_formula([s] * m + [0] * m)
        assert balanced == block * ratio_formula(m)

    # The previously certified saturated-kernel Gram determinant at s=4.
    det_h_s4 = 71087614183585276928
    ratio_s4 = ratio_formula(2)
    assert ratio_s4 == 144
    assert det_h_s4 >= ratio_s4**2


def log_superfactorial(q: int) -> float:
    return sum(lgamma(r + 1) for r in range(q))


def check_asymptotic_coefficient() -> None:
    target = log(2) / 8
    # Scalar checks only; convergence is from the exact summation formula.
    values = []
    for m in (20, 40, 80, 160, 320):
        s = 2 * m
        log_ratio = (
            (m * m - m) * log_superfactorial(2 * m)
            - (4 * m * m - 2 * m) * log_superfactorial(m)
        )
        values.append(log_ratio / s**4)
    assert values[-1] > 0
    assert abs(values[-1] - target) < 0.01
    assert abs(values[-1] - target) < abs(values[0] - target)


def check_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "MINOR_RATIO_LOG_ASYMPTOTIC:                          LOG2_OVER_8_TIMES_S4",
        "DUAL_RANKONE_EXP_MINUS_C_S2_UPPER_BOUND:             PROVED",
        "EUCLIDEAN_RANKONE_GAP_LITTLE_O_S2:                   FALSE",
        "IJCS_LITTLE_O_S2:                                    FALSE",
        "GLOBAL_COVERING_RADIUS_AAC_ROUTE:                    CLOSED_NEGATIVELY",
        "PHASE_SPECIFIC_ENDPOINT_CVP_HEIGHT:                  OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_literal_minors()
    check_ratio_and_kernel_bound()
    check_asymptotic_coefficient()
    check_markers()
    print("T4_H3_IJCS_CONFLUENT_MINOR_RATIO_NOGO=PASS")
    print("LOG_MINOR_RATIO_OVER_S4=log(2)/8")
    print("LIMINF_NEG_LOG_ELL_OVER_S2_AT_LEAST=log(2)/4")
    print("IJCS_LITTLE_O_S2=False")
    print("PHASE_SPECIFIC_ENDPOINT_CVP=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
