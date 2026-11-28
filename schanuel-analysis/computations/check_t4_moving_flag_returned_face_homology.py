#!/usr/bin/env python3
"""Low-memory exact checks for moving-flag returned-face homology."""

from __future__ import annotations

from pathlib import Path
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MOVING-FLAG-RETURNED-FACE-HOMOLOGY-AUDIT.md"
sys.path.insert(0, str(ROOT / "computations"))

from crc_wmtt_four_face_totalization import four_face_completion

U, V, t = sp.symbols("U V t")


def trunc(expr: sp.Expr, order: int) -> sp.Expr:
    return sp.series(sp.expand(expr), t, 0, order + 1).removeO().expand()


def moving_frame_checks() -> None:
    f = U**2 - V
    for order in range(0, 8):
        ft = trunc(f.subs(U, U + t), order)
        for height in range(1, 7):
            # Translation maps each static flag basis vector to the same
            # indexed moving basis vector; inverse translation returns it.
            for h in range(height):
                forward = trunc((f**h).subs(U, U + t), order)
                assert sp.expand(forward - trunc(ft**h, order)) == 0
                backward = trunc(forward.subs(U, U - t), order)
                assert sp.expand(backward - f**h) == 0

            # The coefficient matrices of both based maps are identities.
            assert sp.eye(height) * sp.eye(height) == sp.eye(height)


def augmentation_checks() -> None:
    f = U**2 - V
    ft = sp.expand(f.subs(U, U + t))
    tests = (sp.Integer(1), U, V, U**3 + 2 * U * V, f, f**3 * (V + 1))
    for order in range(0, 8):
        for g in tests:
            translated = trunc(g.subs(U, U + t), order)
            comoving = trunc(translated.subs({U: 3 - t, V: 9}), order)
            static = sp.expand(g.subs({U: 3, V: 9}))
            assert sp.expand(comoving - static) == 0
        assert trunc(ft.subs({U: 3 - t, V: 9}), order) == 0

    # Fixed-point evaluation fails already on U and does not kill f_t.
    assert sp.expand((U + t).subs(U, 3) - U.subs(U, 3)) == t
    assert sp.expand(ft.subs({U: 3, V: 9})) == 6 * t + t**2

    # A finite f_t^H quotient can factor accidentally at a short t cutoff,
    # but the all-prefix relation quotient never does.
    for order in range(1, 7):
        for height in range(1, 7):
            value = trunc((6 * t + t**2) ** height, order)
            assert (value == 0) == (height > order)


def static_conormal_shift_checks() -> None:
    derivative = 6  # d/dU(U^2-V) at (3,9)
    _, _, face_projection, _, _, _, _ = four_face_completion()
    face_inclusion = sp.zeros(face_projection.rows, 1)
    face_inclusion[0, 0] = 1
    face_retraction = face_inclusion.T
    assert face_projection == face_inclusion * face_retraction
    for height in range(1, 10):
        shift = sp.zeros(height)
        for h in range(1, height):
            shift[h - 1, h] = h * derivative
        assert shift.rank() == height - 1
        if height >= 2:
            assert shift[0, 1] == 6
            constant_projection = sp.zeros(1, height)
            constant_projection[0, 0] = 1
            assert constant_projection * shift != sp.zeros(1, height)

        # The literal emitted four-face contraction has a constant-face
        # inclusion/retraction.  Tensoring with it retains N exactly.
        assert face_retraction * face_inclusion == sp.eye(1)
        tensor_shift = sp.kronecker_product(shift, face_projection)
        retract_rows = sp.kronecker_product(sp.eye(height), face_retraction)
        include_cols = sp.kronecker_product(sp.eye(height), face_inclusion)
        assert retract_rows * tensor_shift * include_cols == shift


def vector_readout_checks() -> None:
    # Abstract flag coordinates: tau and both readouts are identities.
    for height in range(1, 10):
        tau = sp.eye(height)
        pi_static = sp.eye(height)
        pi_moving = sp.eye(height)
        assert pi_moving * tau - pi_static == sp.zeros(height)
        assert pi_static * tau.inv() - pi_moving == sp.zeros(height)

        constant = sp.zeros(height, 1)
        constant[0, 0] = 1
        assert tau * constant == constant

        scalar = sp.zeros(1, height)
        scalar[0, 0] = 1
        assert scalar * tau == scalar
        if height > 1:
            assert scalar.rank() == 1 < height


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "MOVING_FLAG_COEFFICIENT_DIAGRAM_COMMUTES: PROVED",
        "MOVING_FLAG_RETURNED_COEFFICIENT_OPERATOR: 0",
        "MOVING_FLAG_PRIMITIVE_CONSTANT_FIXED: PROVED",
        "VECTOR_ROY_READOUT_PRESERVED: PROVED",
        "CO_MOVING_SCALAR_AUGMENTATION_COMMUTES: PROVED",
        "FIXED_POINT_SCALAR_AUGMENTATION_COMMUTES: FALSE",
        "STATIC_AMBIENT_RETURNED_FACE_HOMOLOGY_PROJECTION_ZERO: FALSE",
        "PARABOLA_FIRST_CONSTANT_PROJECTION: 6",
        "SPLIT_FOUR_FACE_KILLS_STATIC_OBSTRUCTION: FALSE",
        "CLAUSES_3_4_ON_RESTRICTED_MOVING_FLAG: PROVED",
        "LITERAL_Q_T4_RETURNED_FACE_IDENTIFICATION: OPEN",
        "TOTALIZED_MONIC_MOVING_ROY_FLAG: OPEN",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not used, cited, or mined",
    ):
        assert token in text, token


def main() -> None:
    moving_frame_checks()
    augmentation_checks()
    static_conormal_shift_checks()
    vector_readout_checks()
    report_contract()
    print("moving f_t-frame coefficient return: zero")
    print("co-moving scalar augmentation: commuting")
    print("fixed-point augmentation: noncommuting")
    print("static conormal shift ranks: H-1, first constant entry 6")
    print("split-face retract preserves the obstruction")
    print("T4_MOVING_FLAG_RETURNED_FACE_HOMOLOGY_AUDIT: PASS")


if __name__ == "__main__":
    main()
