"""Exact finite-packet T2 post-frame Gamma^2 and transverse-Gram audit."""

from __future__ import annotations

from functools import reduce
from itertools import combinations
from pathlib import Path

import sympy as sp

from t2_boundary_signed_cone import boundary_data
from t2_defect_seven_layer_plucker_reduction import LAYERS, layer_rows


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-ACTUAL-POSTFRAME-GAMMA2-TRANSVERSE-GRAM-AUDIT.md"
PAIRS = tuple(combinations(range(10), 2))


def wedge(u: sp.Matrix, v: sp.Matrix) -> sp.Matrix:
    return sp.Matrix([u[i] * v[j] - u[j] * v[i] for i, j in PAIRS])


def gamma2(c: sp.Matrix) -> sp.Matrix:
    values = [c[i] ** 2 for i in range(4)]
    values.extend(c[i] * c[j] for i in range(4) for j in range(i + 1, 4))
    return sp.Matrix(values)


def clear_column(column: sp.Matrix) -> tuple[sp.Matrix, int]:
    denominator = reduce(sp.ilcm, (sp.denom(value) for value in column), 1)
    integral = column * denominator
    assert all(value.q == 1 for value in integral)
    return integral, int(denominator)


def actual_integral_frame(B: int) -> tuple[sp.Matrix, tuple[int, int]]:
    data = boundary_data(B)
    rational = (
        data["recovered_post_defect"]
        if data["recovered_post_defect"] is not None
        else data["post_defect"]
    )
    assert rational.shape == (10, 2) and rational.rank() == 2
    first, d0 = clear_column(rational[:, 0])
    second, d1 = clear_column(rational[:, 1])
    frame = sp.Matrix.hstack(first, second)
    assert frame.rank() == 2
    return frame, (d0, d1)


def vector_maps(frame: sp.Matrix) -> tuple[sp.Matrix, sp.Matrix]:
    n0, n1 = frame[:, 0], frame[:, 1]
    zero = sp.zeros(10, 1)
    A = sp.Matrix.hstack(n0, zero, n1, zero)
    B = sp.Matrix.hstack(zero, n0, zero, n1)
    return A, B


def divided_square_map(A: sp.Matrix, B: sp.Matrix) -> sp.Matrix:
    columns = [wedge(A[:, i], B[:, i]) for i in range(4)]
    columns.extend(
        wedge(A[:, i], B[:, j]) + wedge(A[:, j], B[:, i])
        for i in range(4) for j in range(i + 1, 4)
    )
    return sp.Matrix.hstack(*columns)


def split_basis() -> tuple[sp.Matrix, sp.Matrix]:
    # Generator order: aa,bb,cc,dd,ab,ac,ad,bc,bd,cd.
    z = sp.eye(10)[:, 6]
    kernel = [sp.eye(10)[:, index] for index in range(10) if index not in (6, 7)]
    kernel.append(sp.eye(10)[:, 6] + sp.eye(10)[:, 7])
    Q = sp.Matrix.hstack(z, *kernel)
    assert abs(Q.det()) == 1
    selector = sp.zeros(9, 10)
    selector[:, 1:] = sp.eye(9)
    C = selector * Q.inv()
    assert all(value.q == 1 for value in C)
    return Q, C


def check_packet(B: int) -> dict[str, object]:
    frame, denominators = actual_integral_frame(B)
    A, Bmap = vector_maps(frame)
    L = divided_square_map(A, Bmap)
    p = wedge(frame[:, 0], frame[:, 1])

    expected = sp.zeros(45, 10)
    expected[:, 6] = p
    expected[:, 7] = -p
    assert L == expected
    assert L.rank() == 1

    for c in (
        sp.Matrix([1, 2, 3, 5]),
        sp.Matrix([-2, 0, 4, 1]),
        sp.Matrix([3, -1, -2, 6]),
    ):
        assert L * gamma2(c) == wedge(A * c, Bmap * c)
        assert wedge(A * c, Bmap * c) == (c[0] * c[3] - c[1] * c[2]) * p

    Q, C = split_basis()
    transformed = L * Q
    assert transformed[:, 0] == p
    assert transformed[:, 1:] == sp.zeros(45, 9)
    assert C * Q == sp.zeros(9, 1).row_join(sp.eye(9))
    assert sp.Matrix.vstack(L, C).rank() == 10

    gram = L.T * L + C.T * C
    p_norm = (p.T * p)[0]
    assert p_norm > 0
    assert Q.T * gram * Q == sp.diag(p_norm, *([1] * 9))
    assert gram.det() == p_norm

    pair_index = {pair: index for index, pair in enumerate(PAIRS)}
    visible_layers = tuple(
        any(p[index] != 0 for index in layer_rows(layer, pair_index))
        for layer in LAYERS
    )
    assert all(visible_layers)
    assert sum(value != 0 for value in p) == 45

    return {
        "B": B,
        "branch": "odd" if B % 2 else "even_recovered",
        "frame_denominators": denominators,
        "gamma2_rank": L.rank(),
        "kernel_rank": 10 - L.rank(),
        "all_seven_layers_nonzero": all(visible_layers),
        "nonzero_pluecker_coordinates": 45,
        "gram_positive_by_unimodular_diagonalization": True,
    }


def main() -> None:
    records = tuple(check_packet(B) for B in (5, 6))
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "canonical A_q,B_q on the full raw coefficient source DOES_NOT_EXIST",
        "rank-nine primitive kernel splitting                  PROVED",
        "all-B actual-orbit central survival                    OPEN",
        "full raw/T4 transverse complement                      OPEN",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
    ):
        assert token in text, token

    print({
        "actual_packets": records,
        "nonlinear_map_not_misreported_as_linear": True,
        "all_parameter_claim_from_finite_packets": False,
        "T2_ACTUAL_POSTFRAME_GAMMA2_TRANSVERSE_GRAM": "PASS",
    })


if __name__ == "__main__":
    main()
