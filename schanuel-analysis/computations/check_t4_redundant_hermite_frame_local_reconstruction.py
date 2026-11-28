"""Exact checks for the redundant Hermite-frame local reconstruction audit."""

from __future__ import annotations

from math import ceil, factorial, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-REDUNDANT-HERMITE-FRAME-LOCAL-RECONSTRUCTION-AUDIT.md"


def jet_matrix(m: int, nodes: list[int], rows: int) -> sp.Matrix:
    columns = [(i, j) for j in nodes for i in range(m)]
    return sp.Matrix(
        rows,
        len(columns),
        lambda h, k: (
            0
            if h < columns[k][0]
            else factorial(h)
            // factorial(h - columns[k][0])
            * columns[k][1] ** (h - columns[k][0])
        ),
    )


def embed_columns(local: sp.Matrix, node_start: int, m: int, width: int) -> sp.Matrix:
    result = sp.zeros(m * width, local.cols)
    first = m * node_start
    result[first : first + local.rows, :] = local
    return result


def primitive(vector: sp.Matrix) -> sp.Matrix:
    values = [int(value) for value in vector]
    content = 0
    for value in values:
        content = gcd(content, abs(value))
    return sp.Matrix([value // content for value in values])


def signed_cofactor_kernel(matrix: sp.Matrix) -> sp.Matrix:
    assert matrix.cols == matrix.rows + 1
    values = [(-1) ** column * matrix[:, :column].row_join(matrix[:, column + 1 :]).det()
              for column in range(matrix.cols)]
    vector = primitive(sp.Matrix(values))
    assert matrix * vector == sp.zeros(matrix.rows, 1)
    return vector


def check_two_window_gluing() -> None:
    for m, width, rows in ((2, 7, 5), (3, 8, 8), (3, 9, 10)):
        overlap_needed = ceil(rows / m)
        local_width = ceil((width + overlap_needed) / 2)
        right_start = width - local_width
        assert 2 * local_width - width >= overlap_needed

        full = jet_matrix(m, list(range(width)), rows)
        left = jet_matrix(m, list(range(local_width)), rows)
        right = jet_matrix(m, list(range(right_start, width)), rows)
        overlap = jet_matrix(
            m, list(range(right_start, local_width)), rows
        )
        assert full.rank() == left.rank() == right.rank() == overlap.rank() == rows

        full_kernel = sp.Matrix.hstack(*full.nullspace())
        left_kernel = sp.Matrix.hstack(*left.nullspace())
        right_kernel = sp.Matrix.hstack(*right.nullspace())
        embedded_left = embed_columns(left_kernel, 0, m, width)
        embedded_right = embed_columns(right_kernel, right_start, m, width)
        glued = embedded_left.row_join(embedded_right)
        assert full * glued == sp.zeros(rows, glued.cols)
        assert glued.rank() == full_kernel.rank() == m * width - rows


def check_balanced_minimal_circuit() -> None:
    for m, width in ((2, 3), (2, 5), (3, 4), (3, 5)):
        rows = m * width - 1
        matrix = jet_matrix(m, list(range(width)), rows)
        circuit = signed_cofactor_kernel(matrix)
        assert matrix.rank() == rows

        top = [abs(int(circuit[node * m + (m - 1)])) for node in range(width)]
        assert top[0] > 0
        expected = [int(sp.binomial(width - 1, node) ** m) for node in range(width)]
        assert [sp.Rational(value, top[0]) for value in top] == expected
        assert max(abs(int(value)) for value in circuit) >= max(expected)
        assert max(expected) >= sp.Rational(2 ** (width - 1), width) ** m


def check_exponent_ledger() -> None:
    m_power = sp.Rational(6, 5)
    width_power = sp.Rational(11, 20)
    rows_power = sp.Rational(27, 20)
    dimension_power = m_power + width_power
    log_covol_upper_power = 2 * rows_power
    log_height_power = sp.Integer(1)
    exceptional_power = log_covol_upper_power - log_height_power

    assert dimension_power == sp.Rational(7, 4)
    assert log_covol_upper_power == sp.Rational(27, 10)
    assert exceptional_power == sp.Rational(17, 10)
    assert exceptional_power < dimension_power
    assert rows_power > 1
    assert sp.Rational(19, 20) < 1


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "TWO_OVERLAPPING_FULL_RANK_WINDOWS_SPAN_GLOBAL_KERNEL: PROVED",
        "BV_SHORT_INTEGRAL_FRAME_INF_NORM:                     exp(N/log N)",
        "BV_SHORT_FRAME_EXCEPTIONAL_DIMENSION_POWER:           17/10",
        "BV_SHORT_FRAME_RATIONAL_SPAN_IS_FULL:                  FALSE",
        "MINIMAL_BALANCED_WINDOW_CIRCUIT_HEIGHT:                exp(Omega(T))",
        "MINIMAL_MEMORY_LOCAL_RECONSTRUCTION_IS_SUBCRITICAL:    FALSE",
        "LARGER_WINDOW_EXCEPTIONAL_STATE_ELIMINATION:           OPEN",
        "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                    OPEN",
        "SCHANUEL_PROVED:                                       FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_two_window_gluing()
    check_balanced_minimal_circuit()
    check_exponent_ledger()
    print("PASS: redundant Hermite short subframe and minimal-window barrier")


if __name__ == "__main__":
    main()
