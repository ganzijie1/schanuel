"""Exact small-model checks for the scale-translation spectral bridge."""

from __future__ import annotations

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-CONFLUENT-SCALE-TRANSLATION-SPECTRAL-BRIDGE.md"


def translation(degree: int, step: int) -> sp.Matrix:
    return sp.Matrix(
        degree + 1,
        degree + 1,
        lambda row, column: sp.binomial(column, row) * step ** (column - row)
        if row <= column
        else 0,
    )


def polynomial_matrix(coefficients: list[sp.Rational], matrix: sp.Matrix) -> sp.Matrix:
    result = sp.zeros(matrix.rows)
    power = sp.eye(matrix.rows)
    for coefficient in coefficients:
        result += coefficient * power
        power *= matrix
    return result


def hermite_projector_polynomial(degree_z: int, degree_w: int, selected: int):
    x = sp.symbols("x")
    multiplicity = degree_z + 1
    modulus_selected = (x - 2**selected) ** multiplicity
    other = sp.prod(
        (x - 2**index) ** multiplicity
        for index in range(degree_w + 1)
        if index != selected
    )
    inverse = sp.invert(other, modulus_selected)
    modulus = sp.prod((x - 2**index) ** multiplicity for index in range(degree_w + 1))
    return sp.rem(sp.expand(other * inverse), modulus, domain=sp.QQ), modulus


def main() -> None:
    A, B, U = 2, 2, 1
    block = translation(A, U)
    S = sp.diag(*(2**j * block for j in range(B + 1)))
    x = sp.symbols("x")
    expected_minpoly = sp.prod((x - 2**j) ** (A + 1) for j in range(B + 1))
    assert expected_minpoly.as_poly().degree() == S.rows

    projectors = []
    for selected in range(B + 1):
        polynomial, modulus = hermite_projector_polynomial(A, B, selected)
        assert sp.expand(modulus - expected_minpoly) == 0
        coefficients = [sp.Rational(polynomial.coeff(x, power)) for power in range(S.rows)]
        projector = polynomial_matrix(coefficients, S)
        expected = sp.diag(
            *(sp.eye(A + 1) if j == selected else sp.zeros(A + 1) for j in range(B + 1))
        )
        assert projector == expected
        projectors.append(projector)
    assert sum(projectors, sp.zeros(S.rows)) == sp.eye(S.rows)

    nilpotent = block - sp.eye(A + 1)
    recovered = sum(
        (
            ((-1) ** (order + 1)) * nilpotent**order / sp.Rational(order)
            for order in range(1, A + 1)
        ),
        sp.zeros(A + 1),
    ) / U
    derivative = sp.Matrix(
        A + 1,
        A + 1,
        lambda row, column: column if row + 1 == column else 0,
    )
    assert recovered == derivative

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "SCALE_TRANSLATION_MINIMAL_POLYNOMIAL: PROVED",
        "CONFLUENT_W_DEGREE_PROJECTORS: PROVED",
        "PURE_Z_DERIVATIVE_BY_BLOCK_LOGARITHM: PROVED",
        "ONE_PROJECTOR_FULL_ROY_DENOMINATOR_EXPONENT: 12/5",
        "RESTRICTED_BLOCK_SUFFICIENCY_FOR_FULL_ROY: OPEN",
        "INTRINSIC_W_GRADED_PROJECTOR_DENOMINATOR: 1",
        "RATIONAL_OR_SYMBOLIC_U_HEIGHT_OWNER_REQUIRED: TRUE",
        "THETA_CONFLUENT_MULTIPLICITY_SUPPLIER: OPEN",
        "REMBT_RE6_ACTUAL_BIVARIATE_ATTACHMENT: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text

    print("REMBT_CONFLUENT_SCALE_TRANSLATION_BRIDGE=PASS")
    print("SMALL_MODEL_DIMENSION=9")
    print("THETA_CONFLUENT_MULTIPLICITY_SUPPLIER=OPEN")
    print("REMBT_RE6_ACTUAL_BIVARIATE_ATTACHMENT=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
