#!/usr/bin/env python3
"""Check the homotopy-corrected production-preserving Gamma transfer."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_label_local_gamma_primitive_cone import adjacent_maps, data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-GAMMA-HOMOTOPY-CORRECTED-PRODUCTION-TRANSFER-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def contraction(q: int):
    _phi, _gamma, boundary, targets, sources, _picks = data(q)
    top = [targets.index((q + 1, colour, 0)) for colour in (0, 1)]
    readout = sp.zeros(2, boundary.rows)
    for colour, row in enumerate(top):
        readout[colour, row] = 1
    section = readout.T

    non_top = [row for row in range(boundary.rows) if row not in top]
    square = boundary.extract(non_top, range(boundary.cols))
    inverse = square.inv()
    left_inverse = sp.zeros(boundary.cols, boundary.rows)
    for column, row in enumerate(non_top):
        left_inverse[:, row] = inverse[:, column]
    return boundary, targets, sources, section, readout, left_inverse


def explicit_homotopy(q: int) -> sp.Matrix:
    new = contraction(q + 1)
    sources = new[2]
    collar = len(sources)
    h = sp.zeros(new[0].cols, 2)
    h[sources.index((q + 1, 0, 0)), 0] = 1
    h[sources.index((q + 1, 0, 1)), 0] = 2
    h[sources.index((q + 1, 0, 2)), 0] = 1
    h[sources.index((q + 1, 1, 1)), 0] = -2
    h[collar, 0] = 4

    h[sources.index((q + 1, 0, 1)), 1] = -2
    h[sources.index((q + 1, 0, 2)), 1] = -1
    h[sources.index((q + 1, 1, 1)), 1] = 2
    h[collar, 1] = -4
    return h


def corrected_transfer(q: int):
    old = contraction(q)
    new = contraction(q + 1)
    j0, j1 = adjacent_maps(q)
    h = new[5] * j0 * old[3]
    simple = j0 + new[3] * old[4]
    corrected = simple - new[0] * h * old[4]
    return old, new, j0, j1, h, simple, corrected


def check_uniform_homotopy_and_chain_equation() -> None:
    for q in range(11):
        old, new, j0, j1, h, simple, corrected = corrected_transfer(q)
        assert h == explicit_homotopy(q)
        assert new[0] * h == j0 * old[3]
        assert max(abs(int(value)) for value in h) == 4
        assert sum(value != 0 for value in h) == 9

        assert simple * old[0] == new[0] * j1
        assert corrected * old[0] == new[0] * j1
        assert simple.rank() == simple.cols
        assert smith_factors(simple) == (1,) * simple.cols
        assert new[4] * simple * old[3] == sp.eye(2)
        assert corrected == j0 * (sp.eye(old[0].rows) - old[3] * old[4]) + new[3] * old[4]

        # The correction is a chain homotopy, because pi_q d_q=0.
        homotopy = -h * old[4]
        assert corrected - simple == new[0] * homotopy
        assert homotopy * old[0] == sp.zeros(new[0].cols, old[0].cols)


def check_exact_naturality_primitivity_and_locality() -> None:
    for q in range(11):
        old, new, _j0, j1, _h, _simple, corrected = corrected_transfer(q)
        assert corrected * old[3] == new[3]
        assert new[4] * corrected * old[3] == sp.eye(2)
        assert new[4] * corrected == old[4]

        assert corrected.rank() == corrected.cols
        assert j1.rank() == j1.cols
        assert smith_factors(corrected) == (1,) * corrected.cols
        assert smith_factors(j1) == (1,) * j1.cols
        assert max(abs(int(value)) for value in corrected) == 1
        assert max(abs(int(value)) for value in j1) == 2

        # Adjacent support is literal or in the new boundary layer.
        old_top = [old[1][old[1].index((q + 1, colour, 0))] for colour in (0, 1)]
        new_top = [new[1][new[1].index((q + 2, colour, 0))] for colour in (0, 1)]
        assert all(b[0] - a[0] == 1 and a[1:] == b[1:] for a, b in zip(old_top, new_top))


def check_iterated_growth() -> None:
    start = contraction(0)
    composite0 = sp.eye(start[0].rows)
    composite1 = sp.eye(start[0].cols)
    for q in range(10):
        _old, _new, _j0, j1, _h, _simple, corrected = corrected_transfer(q)
        composite0 = corrected * composite0
        composite1 = j1 * composite1

        assert composite0.rank() == start[0].rows
        assert composite1.rank() == start[0].cols
        assert smith_factors(composite0) == (1,) * start[0].rows
        assert smith_factors(composite1) == (1,) * start[0].cols
        assert max(abs(int(value)) for value in composite0) == 1
        assert max(abs(int(value)) for value in composite1) == 2 ** (q + 1)

        end = contraction(q + 1)
        assert composite0 * start[3] == end[3]


def check_common_source_and_periods() -> None:
    tau, ell3, ell6 = sp.symbols("tau ell3 ell6")
    period = sp.Matrix(
        [
            [tau, 0, ell3],
            [0, tau, ell6],
            [0, 0, 1],
        ]
    )
    for q in range(8):
        old, new, _j0, j1, _h, _simple, corrected = corrected_transfer(q)
        k0 = sp.zeros(new[0].rows + 1, old[0].rows + 1)
        k0[: new[0].rows, : old[0].rows] = corrected
        k0[-1, -1] = 1
        assert k0.rank() == k0.cols
        assert smith_factors(k0) == (1,) * k0.cols

        f_old = sp.zeros(3, old[0].rows + 1)
        f_new = sp.zeros(3, new[0].rows + 1)
        f_old[:2, : old[0].rows] = old[4]
        f_new[:2, : new[0].rows] = new[4]
        f_old[2, -1] = f_new[2, -1] = 1
        assert f_new * k0 == f_old
        assert period * (f_new * k0 * sp.Matrix.hstack(old[3], sp.zeros(old[0].rows, 1)).col_join(sp.Matrix([[0, 0, 1]]))) == period
        assert j1.rank() == old[0].cols


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "SIMPLE_SUM_CHAIN_MAP: TRUE",
        "SIMPLE_SUM_H0: I_2",
        "UNIFORM_HOMOTOPY_MAX_COEFFICIENT: 4",
        "CORRECTED_TRANSFER_EXACT_GRADE_NATURALITY: TRUE",
        "CORRECTED_DEGREE_ZERO_SMITH: ALL_UNITS",
        "CORRECTED_DEGREE_ONE_SMITH: ALL_UNITS",
        "PRODUCTION_BULK_SURVIVES: TRUE",
        "ADJACENT_LABEL_WIDTH: 1",
        "ADJACENT_COEFFICIENT_HEIGHT: log(2)",
        "N_STEP_DEGREE_ONE_MAX_COEFFICIENT: 2^N",
        "N_STEP_LOG_HEIGHT: N*log(2)",
        "COMMON_SOURCE_KUMMER_COMPATIBILITY: TRUE",
        "GROWING_PRIMITIVE_DIRECT_SYSTEM: CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_uniform_homotopy_and_chain_equation()
    check_exact_naturality_primitivity_and_locality()
    check_iterated_growth()
    check_common_source_and_periods()
    check_report_contract()
    print("simple J+i*pi: chain map with H0 identity")
    print("unique local homotopy correction: max coefficient 4")
    print("corrected transfer: exact grade naturality, primitive in both degrees")
    print("production bulk survives; adjacent width 1 and height log(2)")
    print("N-step degree-one height: N log(2)")
    print("common-source and full Kummer period comparison commute")
    print("T4_GAMMA_HOMOTOPY_CORRECTED_PRODUCTION_TRANSFER: PASS")


if __name__ == "__main__":
    main()
