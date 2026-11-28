"""Low-memory exact checker for the relative node-adjunction orbit edge."""

from __future__ import annotations

from itertools import product
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-RELATIVE-NODE-ADJUNCTION-ACTUAL-ORBIT-EDGE-AUDIT.md"

U = sp.symbols("U")

M0 = sp.Matrix(
    [
        [1, 2, 6],
        [2, 6, 0],
        [3, 0, 0],
        [2, 1, 2],
        [-1, 1, 3],
        [1, 1, 1],
    ]
)

M1 = sp.Matrix(
    [
        [3 * U**2 + 2 * U + 1, 6 * U + 2, 6],
        [6 * U + 2, 6, 0],
        [3, 0, 0],
        [2 * U**2 - 2 * U + 4, 2 * U**2 + 2 * U + 2, 2 * U**2 + 6 * U + 4],
        [4 * U - 2, 4 * U + 2, 4 * U + 6],
        [2, 2, 2],
    ]
)

COMPLETION = sp.Matrix(
    [
        [1, 2, 6, -55, 3, 0],
        [2, 6, 0, -165, 0, 0],
        [3, 0, 0, 53, 0, 0],
        [2, 1, 2, 0, 1, 0],
        [-1, 1, 3, 0, 2, 0],
        [1, 1, 1, 0, 0, 1],
    ]
)

Q = sp.Matrix(
    [
        [-18, -3, -28, 54, 0, 0],
        [1943, 324, 3025, -5832, 2, 0],
        [1272, 212, 1980, -3818, 1, 1],
    ]
)


def smith_factors(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[index, index]))
        for index in range(min(normal.rows, normal.cols))
        if normal[index, index]
    )


def check_lattices_and_relative_cone() -> tuple[sp.Matrix, sp.Matrix]:
    assert COMPLETION[:, :3] == M0
    assert COMPLETION.det() == -1
    inverse = COMPLETION.inv()
    assert inverse[3:, :] == Q
    assert Q * M0 == sp.zeros(3)

    full = M0.row_join(M1)
    orbit_factor = U**4 - 12 * U**3 + 12 * U**2 - 2
    assert sp.expand(full.det() + 216 * orbit_factor) == 0

    relative = (Q * M1).applyfunc(sp.factor)
    assert sp.expand(relative.det() - 216 * orbit_factor) == 0
    unit_full = full.subs(U, 1)
    unit_relative = relative.subs(U, 1)
    expected_relative = sp.Matrix(
        [[0, 162, 540], [1, -17492, -58306], [0, -11452, -38172]]
    )
    assert unit_relative == expected_relative
    assert smith_factors(unit_full) == (1, 1, 1, 1, 2, 108)
    assert smith_factors(unit_relative) == (1, 2, 108)

    # Canonical projection of the two-node raw-to-saturated complex to the
    # quotient cone: old node generators vanish, new node generators remain.
    g1 = sp.zeros(3, 3).row_join(sp.eye(3))
    g0 = Q
    assert unit_relative * g1 == g0 * unit_full
    return unit_full, unit_relative


def annihilates_mod(row: sp.Matrix, matrix: sp.Matrix, modulus: int) -> bool:
    return all(int(entry) % modulus == 0 for entry in row * matrix)


def mod4_lifts(character: sp.Matrix, matrix: sp.Matrix) -> list[sp.Matrix]:
    lifts = []
    for correction in product(range(2), repeat=6):
        row = character + 2 * sp.Matrix([correction])
        if annihilates_mod(row, matrix, 4):
            lifts.append(row)
    return lifts


def exact_coordinate_order(matrix: sp.Matrix, coordinate: int) -> int:
    column = matrix.inv()[:, coordinate]
    return int(sp.ilcm(*(entry.q for entry in column)))


def check_marks_and_hasse_square(unit_full: sp.Matrix, unit_relative: sp.Matrix) -> None:
    chi2 = sp.Matrix([[0, 1, 0, 0, 0, 0]])
    chi4 = sp.Matrix([[0, 0, 0, 0, 1, 1]])
    assert annihilates_mod(chi2, unit_full, 2)
    assert annihilates_mod(chi4, unit_full, 2)
    assert mod4_lifts(chi2, unit_full) == []
    lifts4 = mod4_lifts(chi4, unit_full)
    assert len(lifts4) == 4
    assert sp.Matrix([[0, 0, 0, 2, 1, 1]]) in lifts4

    e_z = sp.eye(6)[:, 1]
    e_zw = sp.eye(6)[:, 4]
    cert2 = sp.Matrix([-2, -2, -4, 2, 3, -1])
    cert4 = sp.Matrix([-6, 4, 4, 6, -10, 3])
    assert unit_full * cert2 == 18 * e_z
    assert unit_full * cert4 == 4 * e_zw
    assert exact_coordinate_order(unit_full, 1) == 18
    assert exact_coordinate_order(unit_full, 4) == 4
    assert int((chi2 * (9 * e_z))[0]) % 2 == 1
    assert int((chi4 * e_zw)[0]) % 2 == 1

    # The old-node coefficients in cert2 disappear in the relative quotient.
    f0 = 9 * Q * e_z
    f1 = cert2[3:, :]
    assert f0 == sp.Matrix([-27, 2916, 1908])
    assert f1 == sp.Matrix([2, 3, -1])
    assert unit_relative * f1 == 2 * f0

    # The order-four labelled class also has a relative boundary certificate.
    q_e_zw = Q * e_zw
    assert unit_relative * cert4[3:, :] == 4 * q_e_zw


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "RELATIVE_NODE_ADJUNCTION_ORBIT_EDGE: CONSTRUCTED",
        "UNIT_STEP_RELATIVE_HOMOLOGY: Z_OVER_2_PLUS_Z_OVER_108",
        "UNIT_STEP_TWO_PRIMARY_HOMOLOGY: Z_OVER_2_PLUS_Z_OVER_4",
        "NONZERO_MOD2_TERMINAL_MARK: TRUE",
        "FINITE_ALGEBRAIC_PRODUCTION_CHAIN_MAP_g: CONSTRUCTED",
        "INTRINSIC_ORDER2_HASSE_CHAIN_MAP_f_rel: CONSTRUCTED",
        "EXISTING_HNF_ORDER2_LABELLED_MAP_f: NOT_EMITTED",
        "K2_ROY_ANALYTIC_OWNER: MISSING",
        "ORDER2_LABELLED_ORBIT_MARK: 9*[Z]",
        "ORDER4_LABELLED_ORBIT_MARK: [ZW]",
        "RELATIVE_CYCLIC_HASSE_SQUARE_COMMUTES: TRUE",
        "ADMISSIBLE_ANALYTIC_MOHP: NOT_YET_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    unit_full, unit_relative = check_lattices_and_relative_cone()
    check_marks_and_hasse_square(unit_full, unit_relative)
    check_report_contract()
    print("T4_RELATIVE_NODE_ADJUNCTION_ACTUAL_ORBIT_EDGE=PASS")
    print("RAW_OLD_SATURATED=TRUE; RAW_NEW_SATURATION=AMBIENT")
    print("RELATIVE_SMITH=(1,2,108); TWO_PRIMARY=Z/2+Z/4")
    print("ORDER2_MARK=9[Z]; ORDER4_MARK=[ZW]")
    print("PRODUCTION_g=EXACT; INTRINSIC_HASSE_f_rel=EXACT")
    print("K2_ROY_ANALYTIC_OWNER=MISSING")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
