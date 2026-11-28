"""Exact checks for canonical short-space cross-window observability."""

from __future__ import annotations

from itertools import product
from pathlib import Path

import sympy as sp

from check_t4_bost_hn_exterior_stepanov_semistability import (
    saturated_integer_kernel,
)
from check_t4_multiwindow_exceptional_state_observability import (
    embed,
    jet_matrix,
    kernel_basis,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-CANONICAL-SHORT-SPACE-CROSS-WINDOW-AUDIT.md"


def canonical_short_space(
    basis: sp.Matrix, threshold_squared: int
) -> tuple[sp.Matrix, list[tuple[tuple[int, ...], int]]]:
    gram = basis.T * basis
    inverse = gram.inv()
    bounds = [
        int(sp.floor(sp.sqrt(threshold_squared * inverse[i, i]))) + 1
        for i in range(basis.cols)
    ]
    vectors: list[sp.Matrix] = []
    certificates: list[tuple[tuple[int, ...], int]] = []
    for coefficients in product(
        *[range(-bound, bound + 1) for bound in bounds]
    ):
        if not any(coefficients):
            continue
        coefficient_vector = sp.Matrix(coefficients)
        norm_squared = int((coefficient_vector.T * gram * coefficient_vector)[0])
        if norm_squared <= threshold_squared:
            vectors.append(basis * coefficient_vector)
            certificates.append((coefficients, norm_squared))
    space = sp.Matrix.hstack(*vectors) if vectors else sp.zeros(basis.rows, 0)
    return space, certificates


def check_local_canonical_enumeration() -> tuple[sp.Matrix, dict[int, sp.Matrix]]:
    matrix = jet_matrix(2, 3, 3)
    basis = saturated_integer_kernel(matrix)
    expected_basis = sp.Matrix(
        [
            [2, 3, 4],
            [1, 2, 3],
            [-2, -4, -4],
            [1, 0, 0],
            [0, 1, 0],
            [0, 0, 1],
        ]
    )
    assert basis == expected_basis
    gram = basis.T * basis
    assert gram == sp.Matrix([[10, 16, 19], [16, 30, 34], [19, 34, 42]])
    assert gram.inv() == sp.Matrix(
        [
            [sp.Rational(4, 5), sp.Rational(-1, 5), sp.Rational(-1, 5)],
            [sp.Rational(-1, 5), sp.Rational(59, 130), sp.Rational(-18, 65)],
            [sp.Rational(-1, 5), sp.Rational(-18, 65), sp.Rational(22, 65)],
        ]
    )

    spaces: dict[int, sp.Matrix] = {}
    expected_ranks = {4: 1, 6: 2, 8: 3}
    for threshold, expected_rank in expected_ranks.items():
        space, certificates = canonical_short_space(basis, threshold)
        spaces[threshold] = space
        assert space.rank() == expected_rank
        assert certificates
        # The inverse-Gram coordinate bound makes the enumeration complete.
        for coefficients, norm_squared in certificates:
            vector = sp.Matrix(coefficients)
            for i in range(3):
                assert vector[i] ** 2 <= norm_squared * gram.inv()[i, i]

    representatives = (
        (sp.Matrix([0, -1, 1]), 4),
        (sp.Matrix([-2, 0, 1]), 6),
        (sp.Matrix([-1, -1, 1]), 8),
    )
    for coefficients, norm_squared in representatives:
        vector = basis * coefficients
        assert int((vector.T * vector)[0]) == norm_squared
    return basis, spaces


def check_global_sliding_ranks(spaces: dict[int, sp.Matrix]) -> None:
    m, rows, local_width, width = 2, 3, 3, 6
    global_kernel = kernel_basis(jet_matrix(m, width, rows))
    assert global_kernel.rank() == 9

    shifted_spaces: dict[int, sp.Matrix] = {}
    for threshold in (4, 6, 8):
        shifted = sp.Matrix.hstack(
            *[
                embed(spaces[threshold], start, m, width)
                for start in range(width - local_width + 1)
            ]
        )
        shifted_spaces[threshold] = shifted
    assert shifted_spaces[4].rank() == 4
    assert shifted_spaces[6].rank() == 8
    assert shifted_spaces[8].rank() == 9

    functional = sp.zeros(m * width, 1)
    functional[0] = functional[4] = functional[8] = 1
    assert functional.T * shifted_spaces[6] == sp.zeros(
        1, shifted_spaces[6].cols
    )
    assert (functional.T * global_kernel).rank() == 1
    assert (functional.T * shifted_spaces[8]).rank() == 1

    # Exact shell-rank formula: the old annihilator restricted to the new
    # shifted shell has rank equal to the global rank gain.
    old_annihilator = kernel_basis(shifted_spaces[6].T)
    old_row_space = kernel_basis(global_kernel.T)
    assert old_annihilator.cols == old_row_space.cols + 1
    new_shell = shifted_spaces[8]
    pairing_rank = (old_annihilator.T * new_shell).rank()
    assert pairing_rank == shifted_spaces[8].rank() - shifted_spaces[6].rank() == 1


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "LOCAL_SHORT_SPACE_IS_TRANSLATION_CANONICAL:           PROVED",
        "TWO_THRESHOLD_SHELL_OBSERVABILITY_RANK_FORMULA:       PROVED",
        "CANONICAL_FIXED_THRESHOLD_MULTIWINDOW_OBSERVABILITY:  FALSE_IN_LITERAL_EXAMPLE",
        "LITERAL_CANONICAL_H2_6_LOCAL_RANK:                     2",
        "LITERAL_CANONICAL_H2_6_GLOBAL_SHIFT_RANK:              8_OF_9",
        "LITERAL_CANONICAL_H2_8_GLOBAL_SHIFT_RANK:              9_OF_9",
        "TRANSLATION_AND_OVERLAP_FORCE_CANONICAL_OBSERVABILITY: FALSE",
        "ACTIVE_SHELL_OBSERVABILITY_MINOR:                      OPEN",
        "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                    OPEN",
        "SCHANUEL_PROVED:                                       FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    require_markers()
    _, spaces = check_local_canonical_enumeration()
    check_global_sliding_ranks(spaces)
    print("PASS: canonical short spaces need a shell observability minor")


if __name__ == "__main__":
    main()
