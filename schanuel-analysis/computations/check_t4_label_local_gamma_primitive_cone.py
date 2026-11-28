#!/usr/bin/env python3
"""Check the label-local primitive Gamma repair and its adjacent cone maps."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-LABEL-LOCAL-GAMMA-PRIMITIVE-CONE.md"


def smith_factors(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def gamma_picks(q: int) -> list[tuple[int, int, int]]:
    if q == 0:
        return [(0, 1, 2)]
    return [
        (s, m, k)
        for s in range(q)
        for m, k in ((0, 0), (1, 2))
    ] + [(q, 1, 2)]


def gamma_matrix(q: int) -> sp.Matrix:
    labels = source_labels(q, modes=2, orders=3)
    position = {label: i for i, label in enumerate(labels)}
    gamma = sp.zeros(2 * q + 1, len(labels))
    for row, label in enumerate(gamma_picks(q)):
        gamma[row, position[label]] = 1
    return gamma


def data(q: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix, list, list, list]:
    targets = target_labels(q, ordinary_order=1, colours=1)
    sources = source_labels(q, modes=2, orders=3)
    epicks = gamma_picks(q)
    phi = production_matrix(targets, sources)
    gamma = gamma_matrix(q)
    graph = phi.col_join(gamma)

    # The collar fills the unique omitted nonzero production row.  The two
    # literal top value rows remain the free quotient basis.
    collar = sp.zeros(graph.rows, 1)
    collar[targets.index((q + 1, 1, 1)), 0] = 1
    boundary = graph.row_join(collar)
    return phi, gamma, boundary, targets, sources, epicks


def determinant_certificate(q: int) -> int:
    phi, gamma, _boundary, targets, _sources, _epicks = data(q)
    rows = [
        i
        for i, label in enumerate(targets)
        if label not in ((q + 1, 0, 0), (q + 1, 1, 0), (q + 1, 1, 1))
    ]
    square = phi.extract(rows, range(phi.cols)).col_join(gamma)
    assert square.rows == square.cols
    return int(square.det())


def adjacent_maps(q: int) -> tuple[sp.Matrix, sp.Matrix]:
    """Return J0,J1 with J0 d_q = d_(q+1) J1."""
    _p0, _g0, old, old_targets, old_sources, old_epicks = data(q)
    _p1, _g1, new, new_targets, new_sources, new_epicks = data(q + 1)

    # Degree zero: literal inclusions, plus the one new Gamma row.  On the
    # old boundary that row is the local difference below.
    j0 = sp.zeros(new.rows, old.rows)
    for label in old_targets:
        j0[new_targets.index(label), old_targets.index(label)] = 1
    old_e0 = len(old_targets)
    new_e0 = len(new_targets)
    for label in old_epicks:
        j0[new_e0 + new_epicks.index(label), old_e0 + old_epicks.index(label)] = 1
    correction = new_e0 + new_epicks.index((q, 0, 0))
    j0[correction, old_targets.index((q, 0, 0))] = 1
    j0[correction, old_targets.index((q + 1, 0, 1))] = -1

    # Degree one: literal source inclusion.  The moving collar has the
    # universal four-term local lift written in the report.
    j1 = sp.zeros(new.cols, old.cols)
    for label in old_sources:
        j1[new_sources.index(label), old_sources.index(label)] = 1
    old_collar = len(old_sources)
    new_collar = len(new_sources)
    j1[new_sources.index((q + 1, 0, 1)), old_collar] = 1
    j1[new_sources.index((q + 1, 0, 2)), old_collar] = 1
    j1[new_sources.index((q + 1, 1, 1)), old_collar] = -1
    j1[new_collar, old_collar] = 2
    return j0, j1


def check_local_primitive_family() -> None:
    for q in range(13):
        phi, gamma, boundary, targets, sources, picks = data(q)
        graph = phi.col_join(gamma)
        assert gamma.rows == 2 * q + 1
        assert all(sum(abs(int(x)) for x in gamma.row(i)) == 1 for i in range(gamma.rows))
        assert graph.rank() == len(sources)
        assert smith_factors(graph) == [1] * len(sources)
        assert boundary.rank() == len(sources) + 1
        assert smith_factors(boundary) == [1] * (len(sources) + 1)
        assert boundary.rows - boundary.rank() == 2
        assert targets[-4] == (q + 1, 0, 0)
        assert (q + 1, 1, 0) in targets
        assert len(picks) == 2 * q + 1


def check_unit_minor_recurrence() -> None:
    determinants = [determinant_certificate(q) for q in range(9)]
    assert determinants == [(-1) ** q for q in range(9)]


def check_adjacent_strictness() -> None:
    for q in range(8):
        _p0, _g0, old, *_ = data(q)
        _p1, _g1, new, *_ = data(q + 1)
        j0, j1 = adjacent_maps(q)
        assert j0 * old == new * j1
        assert max(abs(int(x)) for x in j0) == 1
        assert max(abs(int(x)) for x in j1) == 2


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "LABEL_LOCAL_GAMMA_WIDTH: 0",
        "LABEL_LOCAL_GAMMA_ROWS: 2q+1",
        "UNIT_MINOR_DETERMINANT: (-1)^q",
        "AUGMENTED_COKERNEL: Z^2",
        "ADJACENT_CHAIN_MAP_WIDTH: 1",
        "SQUARE_ZERO_CONTINUATION: CONSTRUCTED",
        "ACTUAL_LABEL_OWNER: NEW_MAPPING_CONE_CELLS",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_local_primitive_family()
    check_unit_minor_recurrence()
    check_adjacent_strictness()
    check_report_contract()
    print("Gamma coordinate rows: primitive for q=0..12")
    print("unit minors: det=(-1)^q for q=0..8")
    print("adjacent strict chain maps: verified for q=0..7")
    print("T4_LABEL_LOCAL_GAMMA_PRIMITIVE_CONE: PASS")


if __name__ == "__main__":
    main()
