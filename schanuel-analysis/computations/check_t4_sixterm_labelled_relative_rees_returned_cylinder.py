#!/usr/bin/env python3
"""Check the labelled relative-Rees returned mapping-cylinder endpoint."""

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_gamma_homotopy_corrected_production_transfer import (
    corrected_transfer,
)
from crc_wmtt_four_face_totalization import four_face_completion


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-SIXTERM-LABELLED-RELATIVE-REES-RETURNED-CYLINDER-AUDIT.md"
U = sp.symbols("U")
F = U**2 - U - 1
D = 2


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def coefficient_vector(poly: sp.Expr, size: int) -> sp.Matrix:
    expanded = sp.Poly(sp.expand(poly), U)
    return sp.Matrix([expanded.nth(i) for i in range(size)])


def f_adic_basis(height: int) -> sp.Matrix:
    columns = [
        coefficient_vector(U**r * F**a, D * height)
        for a in range(height)
        for r in range(D)
    ]
    return sp.Matrix.hstack(*columns)


def derivative_operator(height: int) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    basis = f_adic_basis(height)
    derivative_columns = [
        coefficient_vector(sp.diff(U**r * F**a, U), D * height)
        for a in range(height)
        for r in range(D)
    ]
    actual = basis.inv() * sp.Matrix.hstack(*derivative_columns)

    layer = sp.zeros(D * height)
    residue_derivative = sp.Matrix([[0, 1], [0, 0]])
    for a in range(height):
        layer[D * a : D * (a + 1), D * a : D * (a + 1)] = residue_derivative
    returned = actual - layer
    return actual, layer, returned


def multiplication_mod_f() -> sp.Matrix:
    columns = []
    for r in range(D):
        remainder = sp.rem(sp.Poly(U**r * sp.diff(F, U), U), sp.Poly(F, U)).as_expr()
        columns.append(coefficient_vector(remainder, D))
    return sp.Matrix.hstack(*columns)


def check_f_adic_and_returned() -> None:
    m_f = multiplication_mod_f()
    resultant = int(sp.resultant(F, sp.diff(F, U), U))
    assert int(m_f.det()) == resultant == -5

    for height in range(1, 8):
        basis = f_adic_basis(height)
        assert basis.det() == 1
        actual, layer, returned = derivative_operator(height)
        assert actual == layer + returned

        # The returned operator is zero on layer zero and factors through I_H.
        assert returned[:, :D] == sp.zeros(D * height, D)
        relative_returned = returned[:, D:]
        maximum = max((abs(int(value)) for value in relative_returned), default=0)
        assert maximum <= 2 * (height - 1)

        # Its selected lower-layer minor is diag(a M_f), proving (0.6).
        selected_rows = []
        for a in range(1, height):
            selected_rows.extend(range(D * (a - 1), D * a))
            block = relative_returned[
                D * (a - 1) : D * a,
                D * (a - 1) : D * a,
            ]
            assert block == a * m_f
        selected = relative_returned.extract(
            selected_rows, range(D * (height - 1))
        )
        expected_det = sp.factorial(height - 1) ** D * resultant ** (height - 1)
        assert int(selected.det()) == int(expected_det)

        # The based cylinder columns (-R,I) are primitive and have unit Smith.
        cylinder = sp.Matrix.vstack(-relative_returned, sp.eye(D * (height - 1)))
        assert smith_factors(cylinder) == (1,) * (D * (height - 1))
        assert cylinder.rows - cylinder.rank() == D * height

        # Explicit cylinder quotient/retraction identities.
        inclusion = sp.Matrix.vstack(sp.eye(D * height), sp.zeros(D * (height - 1), D * height))
        projection = sp.Matrix.hstack(sp.eye(D * height), returned[:, D:])
        assert projection * inclusion == sp.eye(D * height)
        assert projection * cylinder == sp.zeros(D * height, D * (height - 1))


def check_complete_four_face_tensor() -> None:
    face, *_ = four_face_completion()
    assert smith_factors(face) == (1,) * 8
    for height in range(1, 5):
        _actual, _layer, returned = derivative_operator(height)
        returned = returned[:, D:]
        coefficient_cylinder = sp.Matrix.vstack(
            -returned, sp.eye(D * (height - 1))
        )
        coefficient_target_rank = coefficient_cylinder.rows
        total = sp.Matrix.hstack(
            sp.kronecker_product(face, sp.eye(coefficient_target_rank)),
            sp.kronecker_product(sp.eye(face.rows), coefficient_cylinder),
        )
        factors = smith_factors(total)
        assert factors == (1,) * len(factors)
        assert total.rows - total.rank() == D * height


def check_exact_relative_sequence() -> None:
    for height in range(1, 9):
        rho = sp.zeros(D, D * height)
        rho[:, :D] = sp.eye(D)
        relative = sp.zeros(D * height, D * (height - 1))
        relative[D:, :] = sp.eye(D * (height - 1))
        assert rho * relative == sp.zeros(D, D * (height - 1))
        assert smith_factors(rho) == (1,) * D
        assert smith_factors(relative) == (1,) * (D * (height - 1))
        assert sp.Matrix.hstack(sp.eye(D * height)[:, :D], relative) == sp.eye(D * height)


def check_corrected_gamma_naturality() -> None:
    for q in range(3):
        _old, _new, _j0, _j1, _homotopy, _simple, transfer = corrected_transfer(q)
        for height in range(2, 5):
            _actual, _layer, returned = derivative_operator(height)
            returned = returned[:, D:]
            source_transfer = sp.kronecker_product(
                transfer, sp.eye(D * (height - 1))
            )
            target_transfer = sp.kronecker_product(transfer, sp.eye(D * height))
            old_returned = sp.kronecker_product(sp.eye(transfer.cols), returned)
            new_returned = sp.kronecker_product(sp.eye(transfer.rows), returned)
            assert target_transfer * old_returned == new_returned * source_transfer

            # The unit collar commutes with the same transfer as well.
            old_cylinder = sp.Matrix.vstack(-old_returned, sp.eye(old_returned.cols))
            new_cylinder = sp.Matrix.vstack(-new_returned, sp.eye(new_returned.cols))
            cylinder_target_transfer = sp.diag(target_transfer, source_transfer)
            assert cylinder_target_transfer * old_cylinder == new_cylinder * source_transfer


def check_cross_depth_failure_and_budget() -> None:
    # The top f^H layer vanishes under Q_(H+1)->Q_H, but its derivative does not.
    for height in range(1, 7):
        witness = height * F ** (height - 1) * sp.diff(F, U)
        assert sp.rem(sp.Poly(witness, U), sp.Poly(F**height, U)).as_expr() != 0

    rho = sp.Rational(3, 5)
    gamma_window = sp.Rational(6, 5)
    u = sp.Rational(27, 20)
    assert rho < gamma_window < u
    assert u - gamma_window == sp.Rational(3, 20)
    assert max(rho, gamma_window) == gamma_window
    assert gamma_window + rho == sp.Rational(9, 5)
    assert gamma_window + rho > u
    assert gamma_window + rho - u == sp.Rational(9, 20)


def check_audit_anchors() -> None:
    text = AUDIT.read_text(encoding="utf-8")
    anchors = (
        "LABELLED_RELATIVE_REES_OBJECT_FOR_MONIC_F:       CONSTRUCTED",
        "RELATIVE_FREE_LAYERS_PER_RESIDUE_AND_COLOUR:     H-1",
        "RETURNED_FACE_AS_ACTUAL_CYLINDER_DIFFERENTIAL:   CONSTRUCTED",
        "RETURNED_CYLINDER_DEFORMATION_RETRACT_TO_QH:     PROVED",
        "RETURNED_CYLINDER_NEW_SMITH_FACTORS:             ALL_UNITS",
        "FIXED_H_CORRECTED_GAMMA_ADJACENT_NATURALITY:     STRICT",
        "COMPLETE_FOUR_FACE_TENSOR_COMPATIBILITY:          STRICT",
        "RETURNED_CHARGED_MINOR:                           FORMULA_0_6",
        "FIXED_F_RETURNED_HEIGHT_EXPONENT:                 3/5",
        "COMBINED_GAMMA_WINDOW_HEIGHT_EXPONENT:            6/5",
        "FULL_GAMMA_REPEATED_CHARGED_MINOR_EXPONENT:       9/5_SUPERCRITICAL_NOT_USED",
        "CROSS_H_ACTUAL_DERIVATIVE_NATURALITY:              FALSE",
        "ARBITRARY_PRIME_CONTROLLED_MONICIZATION:           OPEN",
        "ACTUAL_WEIGHTED_T2_SAME_COLUMNS_CONSUMER:          OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
        "z |-> (-R_H z,z)",
        "((H-1)!)^d abs(Res(f,partial f))^(H-1)",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_f_adic_and_returned()
    check_complete_four_face_tensor()
    check_exact_relative_sequence()
    check_corrected_gamma_naturality()
    check_cross_depth_failure_and_budget()
    check_audit_anchors()
    print("labelled relative Rees object: rank d(H-1) plus reduced layer")
    print("returned mapping cylinder: based contraction, new Smith factors all 1")
    print("corrected Gamma fixed-H adjacent naturality: strict")
    print("returned charged minor: ((H-1)!)^d Res(f,f')^(H-1)")
    print("T4_SIXTERM_LABELLED_RELATIVE_REES_RETURNED_CYLINDER: PASS")


if __name__ == "__main__":
    main()
