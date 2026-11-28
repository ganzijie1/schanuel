"""Exact checks for multiwindow exceptional-state observability."""

from __future__ import annotations

from math import factorial, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MULTIWINDOW-EXCEPTIONAL-STATE-OBSERVABILITY-AUDIT.md"


def jet_matrix(m: int, width: int, rows: int, start: int = 0) -> sp.Matrix:
    columns = [(i, start + j) for j in range(width) for i in range(m)]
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


def kernel_basis(matrix: sp.Matrix) -> sp.Matrix:
    vectors = matrix.nullspace()
    return sp.Matrix.hstack(*vectors) if vectors else sp.zeros(matrix.cols, 0)


def embed(local: sp.Matrix, start: int, m: int, width: int) -> sp.Matrix:
    result = sp.zeros(m * width, local.cols)
    result[m * start : m * start + local.rows, :] = local
    return result


def primitive(vector: sp.Matrix) -> sp.Matrix:
    denominator = sp.ilcm(*[value.q for value in vector])
    values = [int(value * denominator) for value in vector]
    content = 0
    for value in values:
        content = gcd(content, abs(value))
    return sp.Matrix([value // content for value in values])


def aligned_literal_example() -> tuple[sp.Matrix, list[sp.Matrix], list[sp.Matrix]]:
    m, rows, width, local_width = 2, 3, 6, 3
    global_kernel = kernel_basis(jet_matrix(m, width, rows))
    local_kernels = [
        embed(
            kernel_basis(jet_matrix(m, local_width, rows, start)),
            start,
            m,
            width,
        )
        for start in range(width - local_width + 1)
    ]

    functional = sp.zeros(m * width, 1)
    functional[2] = 1
    functional[6] = 1
    short_spaces: list[sp.Matrix] = []
    for local in local_kernels:
        restriction = functional.T * local
        assert restriction.rank() == 1
        coefficient_kernel = kernel_basis(restriction)
        rational_space = local * coefficient_kernel
        integral_columns = [primitive(rational_space[:, j]) for j in range(rational_space.cols)]
        short_spaces.append(sp.Matrix.hstack(*integral_columns))

    return global_kernel, local_kernels, short_spaces


def check_literal_aligned_exception() -> None:
    global_kernel, local_kernels, short_spaces = aligned_literal_example()
    assert global_kernel.rank() == 9
    assert all(local.rank() == 3 for local in local_kernels)
    assert sp.Matrix.hstack(*local_kernels).rank() == 9
    assert all(space.rank() == 2 for space in short_spaces)

    functional = sp.zeros(12, 1)
    functional[2] = functional[6] = 1
    for space in short_spaces:
        assert functional.T * space == sp.zeros(1, space.cols)
        for column in range(space.cols):
            norm_squared = int((space[:, column].T * space[:, column])[0])
            assert norm_squared <= 18

    assert [
        sp.Matrix.hstack(*short_spaces[:count]).rank() for count in range(1, 5)
    ] == [2, 4, 6, 8]
    assert (functional.T * global_kernel).rank() == 1


def check_third_window_quotient_gate() -> None:
    # A finite exact model of E12 and the induced third-window map.
    ambient = sp.eye(5)
    u1 = ambient[:, [0, 1]]
    u2 = ambient[:, [1, 2]]
    u3_fail = ambient[:, [0, 2]]
    u3_close = ambient[:, [3, 4]]
    base = u1.row_join(u2)
    exceptional_dimension = 5 - base.rank()
    assert exceptional_dimension == 2
    assert 5 - base.row_join(u3_fail).rank() == 2
    assert 5 - base.row_join(u3_close).rank() == 0

    # The annihilator dimension equals the quotient dimension exactly.
    annihilator = kernel_basis(base.T)
    assert annihilator.cols == exceptional_dimension
    assert (annihilator.T * u3_fail).rank() == 0
    assert (annihilator.T * u3_close).rank() == exceptional_dimension


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "MULTIWINDOW_SUM_ANNIHILATOR_IDENTITY:                 PROVED",
        "THIRD_WINDOW_CLOSES_IFF_EXCEPTIONAL_MAP_SURJECTIVE:  PROVED",
        "LOCAL_CODIMENSION_BOUNDS_FORCE_OBSERVABILITY:         FALSE",
        "LOCAL_COVOLUME_BOUNDS_FORCE_OBSERVABILITY:            FALSE",
        "ALIGNED_RATIONAL_EXCEPTION_FOR_ANY_FINITE_WINDOW_SET: PROVED",
        "LITERAL_ALL_SLIDING_WINDOWS_CODIM_ONE_EXCEPTION:      CERTIFIED",
        "UNCONDITIONAL_EXCEPTIONAL_POWER_BELOW_17_OVER_10:     NOT_PROVED",
        "CROSS_WINDOW_SHORT_SPACE_OBSERVABILITY:               OPEN",
        "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                   OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_literal_aligned_exception()
    check_third_window_quotient_gate()
    print("PASS: multiwindow closure requires a cross-window observability rank theorem")


if __name__ == "__main__":
    main()
