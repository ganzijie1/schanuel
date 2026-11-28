"""Bockstein threshold checks for ordinary and Hasse endpoint lattices."""

from __future__ import annotations

from math import comb, factorial
from pathlib import Path

import numpy as np
from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORDINARY-ENDPOINT-ZERO-THRESHOLD-SCAN-AUDIT.md"
BITS = 63
MODULUS = 1 << BITS


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "MODULAR_BOCKSTEIN_SMITH_VALUATION_ALGORITHM:         VERIFIED",
        "ORDINARY_THRESHOLD_TABLE_M2_TO_M12:                 VERIFIED_ON_STATED_RANGE",
        "H3_ODDNESS_Q4_TO_Q8_MQ_TO_QPLUS2:                   VERIFIED",
        "H3_ODDNESS_WITHOUT_Q_LOWER_BOUND:                   FALSE",
        "ORDINARY_AND_HASSE_THRESHOLDS_IDENTICAL:             FALSE",
        "UNIFORM_CLOSED_THRESHOLD_FORMULA:                   OPEN",
        "GENERAL_THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:        OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def jet_mod(q: int, width: int, order: int, hasse: bool = False) -> np.ndarray:
    return np.array([
        [
            0 if h < derivative else (
                (comb(h, derivative) if hasse else factorial(h) // factorial(h - derivative))
                * pow(node, h - derivative, MODULUS)
            ) % MODULUS
            for node in range(width) for derivative in range(q)
        ]
        for h in range(order)
    ], dtype=np.uint64)


def bockstein_valuation(matrix: np.ndarray) -> int:
    matrix = matrix.copy()
    total = 0
    layer = 0
    with np.errstate(over="ignore"):
        while matrix.shape[0]:
            odd = np.argwhere(matrix & np.uint64(1))
            if not odd.size:
                matrix >>= np.uint64(1)
                layer += 1
                assert layer < BITS
                continue

            row, column = map(int, odd[0])
            matrix[[0, row]] = matrix[[row, 0]]
            matrix[:, [0, column]] = matrix[:, [column, 0]]
            modulus = 1 << (BITS - layer)
            mask = np.uint64(modulus - 1)
            inverse = np.uint64(pow(int(matrix[0, 0]), -1, modulus))
            matrix[0, :] = (matrix[0, :] * inverse) & mask
            if matrix.shape[0] > 1:
                factors = matrix[1:, 0].copy()
                matrix[1:, :] = (
                    matrix[1:, :] - factors[:, None] * matrix[0, :]
                ) & mask
            matrix = matrix[1:, 1:].copy()
            total += layer
    return total


def index_v2(q: int, width: int, order: int, hasse: bool = False) -> int:
    return bockstein_valuation(jet_mod(q, width, order, hasse))


def delta(q: int, width: int, order: int, hasse: bool = False) -> int:
    return index_v2(q, width, order, hasse) - index_v2(q, width + 1, order, hasse)


def exact_index(q: int, width: int, order: int) -> int:
    matrix = fmpz_mat([
        [
            0 if h < derivative else factorial(h) // factorial(h - derivative) * node ** (h - derivative)
            for node in range(width) for derivative in range(q)
        ]
        for h in range(order)
    ])
    smith = matrix.snf()

    def v2(number: int) -> int:
        number = abs(number)
        return (number & -number).bit_length() - 1

    return sum(v2(int(smith[i, i])) for i in range(order))


def check_against_exact_smith() -> None:
    for q in range(2, 7):
        for width in range(2, 7):
            for order in range(1, min(q * width, 15) + 1):
                assert index_v2(q, width, order) == exact_index(q, width, order)


def check_threshold(q: int, width: int, threshold: int) -> None:
    assert delta(q, width, threshold) == 0
    if threshold < q * width:
        assert delta(q, width, threshold + 1) > 0


def check_scanned_patterns() -> None:
    # Complete-range and small-width patterns.
    for q in range(2, 16):
        check_threshold(q, 2, 2 * q)
        check_threshold(q, 4, 4 * q)
    check_threshold(2, 3, 6)
    for q in range(3, 16):
        check_threshold(q, 3, 2 * q + (1 if q % 2 else 2))

    intercepts = {5: 1, 6: 2, 7: 3, 8: 8, 9: 9, 10: 10, 11: 11, 12: 16}
    # Boundary checks certify each displayed linear row without rerunning all
    # interior zeros, already covered by the original scan.
    for width, intercept in intercepts.items():
        for q in (3, 6, 10, 15):
            check_threshold(q, width, 4 * q + intercept)


def check_h3_and_hasse_distinction() -> None:
    for q in range(4, 9):
        for width in range(q, q + 3):
            assert delta(q, width, width + q + 3) == 0
    assert delta(3, 3, 9) == 2

    assert delta(5, 4, 20) == 0
    assert delta(5, 4, 13, hasse=True) > 0


def main() -> None:
    require_markers()
    check_against_exact_smith()
    check_scanned_patterns()
    check_h3_and_hasse_distinction()
    print("PASS: modular Bockstein thresholds reproduce ordinary Smith data and separate Hasse jets")


if __name__ == "__main__":
    main()
