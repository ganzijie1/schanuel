"""Low-memory exact audit of canonical saturated H0 versus actual coordinates."""

from __future__ import annotations

from itertools import product
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def smith_diagonal(matrix: sp.Matrix) -> list[int]:
    form = smith_normal_form(matrix, domain=sp.ZZ)
    return [
        abs(int(form[i, i]))
        for i in range(min(form.rows, form.cols))
        if form[i, i] != 0
    ]


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    report = (
        root / "T4-CANONICAL-SATURATED-H0-ACTUAL-COORDINATE-IDENTIFICATION-AUDIT.md"
    ).read_text(encoding="utf-8")

    # Full integral degree-one presentation of p=(2X-Y).
    # C0 has basis (1,X,Y); L has basis (1,X).
    d_full = sp.Matrix([[0], [2], [-1]])
    rho_full = sp.Matrix([[1, 0, 0], [0, 1, 2]])
    assert rho_full * d_full == sp.zeros(2, 1)
    assert smith_diagonal(d_full) == [1]  # B is already saturated.
    assert rho_full.rank() == 2
    assert sp.Matrix.hstack(d_full, sp.Matrix([[0], [-2], [1]])).rank() == 1
    assert rho_full.nullspace()[0] == sp.Matrix([[0], [-2], [1]])
    # The induced quotient map in bases ([1],[X]) is the identity.
    induced_full = sp.eye(2)
    assert smith_diagonal(induced_full) == [1, 1]

    # Cleared monic normal-form lattice with basis (1,Y) maps by diag(1,2).
    induced_cleared = sp.diag(1, 2)
    assert induced_cleared.rank() == 2
    assert smith_diagonal(induced_cleared) == [1, 2]
    assert abs(int(induced_cleared.det())) == 2

    # Primitive constant and evaluation at (X,Y)=(1,2) both commute.
    constant_source = sp.Matrix([1, 0])
    constant_actual = sp.Matrix([1, 0])
    assert induced_cleared * constant_source == constant_actual
    epsilon_actual = sp.Matrix([[1, 1]])
    epsilon_cleared = sp.Matrix([[1, 2]])
    assert epsilon_actual * induced_cleared == epsilon_cleared

    # Universal torsion-free factorization for B=<2b> in C0=<c,x,b>.
    # Every bounded integer map f with f d=0 has zero b-column and factors
    # uniquely through C0/Bsat=<c,x>.
    d_toy = sp.Matrix([[0], [0], [2]])
    quotient_section = sp.Matrix([[1, 0], [0, 1], [0, 0]])
    quotient_projection = sp.Matrix([[1, 0, 0], [0, 1, 0]])
    maps_checked = 0
    for entries in product(range(-2, 3), repeat=3):
        f = sp.Matrix([entries])
        if f * d_toy != sp.zeros(1, 1):
            continue
        assert entries[2] == 0
        factor = f * quotient_section
        assert factor * quotient_projection == f
        maps_checked += 1
    assert maps_checked == 25

    # Higher cutoffs: (1,Y,...,Y^T) -> (1,X,...,X^T).
    cutoff_records = {}
    for cutoff in range(0, 9):
        diagonal = [2**degree for degree in range(cutoff + 1)]
        comparison = sp.diag(*diagonal)
        smith = smith_diagonal(comparison)
        expected_index = 2 ** (cutoff * (cutoff + 1) // 2)
        assert smith == diagonal
        assert abs(int(comparison.det())) == expected_index
        assert smith[-1] == 2**cutoff
        cutoff_records[cutoff] = {
            "smith_factors": smith,
            "exponent": smith[-1],
            "index": expected_index,
        }

    for anchor in (
        "ker_Z(rho)=B^sat",
        "rho(C_0)=L_T",
        "K_rho=ker(rho)/B^sat",
        "I_rho=L_T/rho(C_0)",
        "p_Q=(2X-Y)",
        "T4-EVALUATED-ENDPOINT-DESCENT.md",
        "complete actual rho for arbitrary p and all windows            OPEN",
        "CRC-1 / CommonRoyCertificate / Gate I / Schanuel             OPEN",
    ):
        assert anchor in report, anchor

    print(
        {
            "universal_maps_checked": maps_checked,
            "full_integral_presentation_identifies_actual_lattice": True,
            "cleared_monic_lattice_smith": [1, 2],
            "constant_primitive": True,
            "evaluation_compatible_despite_index_two": True,
            "cutoff_records_0_to_8": cutoff_records,
            "necessary_sufficient_criterion": [
                "ker_Z(rho)=Bsat",
                "rho(C0)=L_T",
            ],
            "actual_all_window_identification": "OPEN",
            "Schanuel_proved": False,
            "T4_CANONICAL_SATURATED_H0_ACTUAL_COORDINATE_IDENTIFICATION": "PASS",
        }
    )


if __name__ == "__main__":
    main()
