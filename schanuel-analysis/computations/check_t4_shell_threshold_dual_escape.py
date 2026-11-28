"""Exact checks for the shell-threshold dual-escape audit."""

from __future__ import annotations

from itertools import product
from pathlib import Path

import sympy as sp

from check_t4_bost_hn_exterior_stepanov_semistability import (
    saturated_integer_kernel,
)
from check_t4_canonical_short_space_cross_window import canonical_short_space
from check_t4_multiwindow_exceptional_state_observability import (
    embed,
    jet_matrix,
    kernel_basis,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SHELL-THRESHOLD-DUAL-ESCAPE-AUDIT.md"


def check_sliding_block_model_and_escape() -> None:
    m, rows, local_width, width = 2, 3, 3, 6
    local_matrix = jet_matrix(m, local_width, rows)
    local_lattice = saturated_integer_kernel(local_matrix)
    gram = local_lattice.T * local_lattice
    short_six, _ = canonical_short_space(local_lattice, 6)
    short_eight, _ = canonical_short_space(local_lattice, 8)

    shifted_six = sp.Matrix.hstack(
        *[
            embed(short_six, start, m, width)
            for start in range(width - local_width + 1)
        ]
    )
    shifted_eight = sp.Matrix.hstack(
        *[
            embed(short_eight, start, m, width)
            for start in range(width - local_width + 1)
        ]
    )
    global_kernel = kernel_basis(jet_matrix(m, width, rows))
    dual_behavior = kernel_basis(shifted_six.T)
    assert shifted_six.rank() == 8
    assert shifted_eight.rank() == global_kernel.rank() == 9
    assert dual_behavior.cols - rows == global_kernel.rank() - shifted_six.rank() == 1

    functional = sp.zeros(m * width, 1)
    functional[0] = functional[4] = functional[8] = 1
    assert shifted_six.T * functional == sp.zeros(shifted_six.cols, 1)
    assert (global_kernel.T * functional).rank() == 1

    patterns = (
        sp.Matrix([1, 0, 0, 0, 1, 0]),
        sp.Matrix([0, 0, 1, 0, 0, 0]),
    )
    inverse = gram.inv()
    for pattern in patterns:
        best = None
        # If a vector has norm squared <=8, inverse-Gram Cauchy bounds its
        # three coefficient coordinates by this finite exact box.
        bounds = [
            int(sp.floor(sp.sqrt(8 * inverse[i, i]))) + 1 for i in range(3)
        ]
        for coefficients in product(
            *[range(-bound, bound + 1) for bound in bounds]
        ):
            if not any(coefficients):
                continue
            vector = local_lattice * sp.Matrix(coefficients)
            pairing = int((pattern.T * vector)[0])
            if pairing:
                norm_squared = int((vector.T * vector)[0])
                if best is None or norm_squared < best:
                    best = norm_squared
        assert best == 8


def check_saturated_skew_escape_obstruction() -> None:
    for parameter in (2, 5, 20):
        basis = sp.Matrix(
            [[1, 0], [0, 1], [0, parameter]]
        )
        # A maximal minor equals one, so the column lattice is saturated.
        minors = (
            basis[[0, 1], :].det(),
            basis[[0, 2], :].det(),
            basis[[1, 2], :].det(),
        )
        assert sp.gcd_list(list(minors)) == 1
        gram = basis.T * basis
        covol_squared = gram.det()
        assert covol_squared == 1 + parameter**2

        ambient = sp.Matrix([0, 1, 0])
        projector = basis * gram.inv() * basis.T
        dual = projector * ambient
        assert dual == sp.Matrix(
            [0, sp.Rational(1, 1 + parameter**2), sp.Rational(parameter, 1 + parameter**2)]
        )
        assert sp.factor((dual.T * dual)[0]) == sp.Rational(1, 1 + parameter**2)

        # Pairing with a*v1+b*v2 is b, so the shortest nonzero layer has
        # b=+-1 and a=0.
        escape_squared = 1 + parameter**2
        assert escape_squared == covol_squared
        assert escape_squared > sp.sqrt(covol_squared)


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "WINDOW_OBSERVABILITY_MINMAX_THRESHOLD:              PROVED",
        "COMMON_ANNIHILATOR_EQUALS_ALL_LOCAL_ESCAPE_GT_H:    PROVED",
        "SLIDING_BLOCK_DUAL_SUBSHIFT_MODEL:                   PROVED",
        "DUAL_NORM_GIVES_REQUIRED_ESCAPE_UPPER_BOUND:         FALSE",
        "COVOLUME_MEAN_CONTROLS_ESCAPE_RADIUS:                FALSE",
        "LITERAL_CANONICAL_OBSERVABILITY_THRESHOLD_SQUARED:  8",
        "ACTIVE_ESCAPE_RADIUS_BELOW_EXP_oN:                   OPEN",
        "ACTIVE_SHELL_OBSERVABILITY_MINOR:                    OPEN",
        "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                  OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_sliding_block_model_and_escape()
    check_saturated_skew_escape_obstruction()
    print("PASS: shell observability equals a local-dual escape threshold")


if __name__ == "__main__":
    main()
