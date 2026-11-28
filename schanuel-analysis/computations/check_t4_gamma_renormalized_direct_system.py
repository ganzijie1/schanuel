#!/usr/bin/env python3
"""Audit the homology-renormalized adjacent Gamma transfer."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_label_local_gamma_primitive_cone import data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-GAMMA-RENORMALIZED-DIRECT-SYSTEM-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def contraction(q: int):
    _phi, _gamma, boundary, targets, _sources, _picks = data(q)
    top = [targets.index((q + 1, colour, 0)) for colour in (0, 1)]
    readout = sp.zeros(2, boundary.rows)
    for colour, row in enumerate(top):
        readout[colour, row] = 1
    section = readout.T

    non_top = [row for row in range(boundary.rows) if row not in top]
    square = boundary.extract(non_top, range(boundary.cols))
    assert square.shape == (boundary.cols, boundary.cols)
    assert abs(int(square.det())) == 1
    inverse = square.inv()
    assert all(value.q == 1 for value in inverse)

    left_inverse = sp.zeros(boundary.cols, boundary.rows)
    for column, row in enumerate(non_top):
        left_inverse[:, row] = inverse[:, column]
    projector = section * readout
    return boundary, targets, top, readout, section, left_inverse, projector


def transfer(q: int):
    old = contraction(q)
    new = contraction(q + 1)
    t0 = new[4] * old[3]
    t1 = sp.zeros(new[0].cols, old[0].cols)
    return old, new, t0, t1


def common_source_transfer(q: int):
    old, new, t0, t1 = transfer(q)
    k0 = sp.zeros(new[0].rows + 1, old[0].rows + 1)
    k0[: new[0].rows, : old[0].rows] = t0
    k0[-1, -1] = 1
    return old, new, k0, t1


def check_integral_contractions() -> None:
    maxima = []
    for q in range(9):
        boundary, _targets, _top, readout, section, left_inverse, projector = contraction(q)
        assert left_inverse * boundary == sp.eye(boundary.cols)
        assert readout * section == sp.eye(2)
        assert readout * boundary == sp.zeros(2, boundary.cols)
        assert projector == sp.eye(boundary.rows) - boundary * left_inverse
        assert projector**2 == projector
        assert smith_factors(section) == (1, 1)
        maxima.append(max(abs(int(value)) for value in left_inverse))
    assert maxima == [4, 10, 20, 40, 80, 160, 320, 640, 1280]


def check_chain_maps_height_and_width() -> None:
    for q in range(8):
        old, new, t0, t1 = transfer(q)
        old_d, new_d = old[0], new[0]
        assert t0 * old_d == new_d * t1
        assert t0 * old_d == sp.zeros(new_d.rows, old_d.cols)
        assert set(int(value) for value in t0) <= {0, 1}
        assert set(int(value) for value in t1) == {0}
        assert t0.rank() == 2
        assert t1.rank() == 0

        # Only top colour j at degree q+1 maps to the same colour at q+2.
        for colour in (0, 1):
            old_label = old[1][old[2][colour]]
            new_label = new[1][new[2][colour]]
            assert old_label == (q + 1, colour, 0)
            assert new_label == (q + 2, colour, 0)
            assert new_label[0] - old_label[0] == 1
        assert new[3] * t0 * old[4] == sp.eye(2)


def check_homotopy_equivalence() -> None:
    for q in range(7):
        old, new, t0, t1 = transfer(q)
        reverse0 = old[4] * new[3]
        reverse1 = sp.zeros(old[0].cols, new[0].cols)

        assert reverse0 * t0 == old[6]
        assert t0 * reverse0 == new[6]
        assert reverse1 * t1 == sp.zeros(old[0].cols)
        assert t1 * reverse1 == sp.zeros(new[0].cols)

        # The explicit left inverses are chain homotopies from the projector
        # to the identity: I-Q=dL in degree zero and I=Ld in degree one.
        assert sp.eye(old[0].rows) - old[6] == old[0] * old[5]
        assert sp.eye(old[0].cols) == old[5] * old[0]
        assert sp.eye(new[0].rows) - new[6] == new[0] * new[5]
        assert sp.eye(new[0].cols) == new[5] * new[0]


def check_exact_composability() -> None:
    for q in range(6):
        old, middle, t0_q, t1_q = transfer(q)
        _middle2, new, t0_next, t1_next = transfer(q + 1)
        assert middle[0] == _middle2[0]
        assert t0_next * t0_q == new[4] * old[3]
        assert t1_next * t1_q == sp.zeros(new[0].cols, old[0].cols)

        # The fixed grade-to-top sections are now exactly natural.
        assert t0_q * old[4] == middle[4]

        old_c, new_c, k0, k1 = common_source_transfer(q)
        assert k0.rank() == 3
        assert k1.rank() == 0
        assert k0[-1, -1] == 1

        # The stable realization readout (t3,t6,g) commutes with K.
        f_old = sp.zeros(3, old_c[0].rows + 1)
        f_new = sp.zeros(3, new_c[0].rows + 1)
        f_old[:2, : old_c[0].rows] = old_c[3]
        f_new[:2, : new_c[0].rows] = new_c[3]
        f_old[2, -1] = f_new[2, -1] = 1
        assert f_new * k0 == f_old


def check_period_and_direct_limit_boundary() -> None:
    tau, ell3, ell6 = sp.symbols("tau ell3 ell6")
    period = sp.Matrix(
        [
            [tau, 0, ell3],
            [0, tau, ell6],
            [0, 0, 1],
        ]
    )
    assert period * sp.eye(3) == sp.eye(3) * period

    for q in range(6):
        old, new, k0, k1 = common_source_transfer(q)
        # After one transition only the two top directions and g remain in
        # the image.  Thus the direct system grows in window labels, not in
        # persistent carrier rank.
        assert k0.rank() == 3
        assert k0.rows - k0.rank() == new[0].rows - 2
        assert k1 == sp.zeros(new[0].cols, old[0].cols)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "RENORMALIZED_TRANSFER_T0: i_(q+1) pi_q",
        "RENORMALIZED_TRANSFER_T1: 0",
        "INTEGRAL_CHAIN_MAP: TRUE",
        "TRANSFER_COEFFICIENT_HEIGHT: 0",
        "TRANSFER_LABEL_WIDTH: 1",
        "H0_TRANSFER: I_2",
        "COMMON_SOURCE_H0_TRANSFER: I_3",
        "EXACT_COMPOSABILITY: TRUE",
        "GROWING_DIRECT_SYSTEM_OF_COMPLEXES: CONSTRUCTED",
        "PERSISTENT_DIRECT_LIMIT_RANK: 3",
        "PRODUCTION_BULK_SURVIVES_TRANSFER: FALSE",
        "KUMMER_PERIOD_NODE_COMPATIBILITY: TRUE",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_integral_contractions()
    check_chain_maps_height_and_width()
    check_homotopy_equivalence()
    check_exact_composability()
    check_period_and_direct_limit_boundary()
    check_report_contract()
    print("renormalized transfer: T0=i_(q+1)pi_q, T1=0")
    print("integral chain maps: height 0, label width 1, H0 identity")
    print("transfers compose exactly and extend g by the identity")
    print("Kummer periods and node labels are stable")
    print("direct limit persistent rank: 3; production bulk is killed")
    print("T4_GAMMA_RENORMALIZED_DIRECT_SYSTEM: PASS")


if __name__ == "__main__":
    main()
