"""Low-memory exact audit of the first finite actual MOHP attempt."""

from __future__ import annotations

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FIRST-FINITE-ACTUAL-MOHP-PROTOTYPE-AUDIT.md"

Z, W, X, u = sp.symbols("Z W X u")
BASIS = (sp.Integer(1), Z, Z**2, W, Z * W, Z**2 * W)
PSTAR = 1 + 2 * Z + 3 * Z**2 + (2 - Z + Z**2) * W


def coordinates(poly: sp.Expr) -> sp.Matrix:
    expanded = sp.Poly(sp.expand(poly), Z, W)
    return sp.Matrix([expanded.coeff_monomial(monomial) for monomial in BASIS])


def scale_translate(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.sympify(poly).subs({Z: Z + 1, W: 2 * W}, simultaneous=True))


def roy_derivative(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def iterate(function, value: sp.Expr, count: int) -> sp.Expr:
    for _ in range(count):
        value = function(value)
    return value


def check_fixed_step_type_loss() -> None:
    production = sp.Matrix(
        [
            [7, 0, 5, 0, 13, 0, 8, 0],
            [0, 0, 0, 0, -4, 0, 12, 0],
            [0, 0, 0, 0, 9, 0, 6, 0],
        ]
    )
    evaluation = sp.Matrix([[1, u, u**2]])
    specialized = (evaluation * production).applyfunc(sp.expand)
    expected = sp.Matrix(
        [[7, 0, 5, 0, 13 - 4 * u + 9 * u**2, 0, 8 + 12 * u + 6 * u**2, 0]]
    )
    assert specialized == expected

    # The integer row is primitive for every u because it contains 7 and 5.
    bezout_source = sp.Matrix([-2, 0, 3, 0, 0, 0, 0, 0])
    assert (specialized * bezout_source)[0] == 1


def check_actual_orbit_packet() -> None:
    step = sp.Matrix.hstack(*(coordinates(scale_translate(monomial)) for monomial in BASIS))
    expected = sp.Matrix(
        [
            [1, 1, 1, 0, 0, 0],
            [0, 1, 2, 0, 0, 0],
            [0, 0, 1, 0, 0, 0],
            [0, 0, 0, 2, 2, 2],
            [0, 0, 0, 0, 2, 4],
            [0, 0, 0, 0, 0, 2],
        ]
    )
    assert step == expected
    assert sp.factor(step.charpoly(X).as_expr()) == (X - 1) ** 3 * (X - 2) ** 3

    identity = sp.eye(6)
    annihilator = (step - identity) ** 3 * (step - 2 * identity) ** 3
    assert annihilator == sp.zeros(6)
    # Each block really has nilpotency index three, so neither exponent drops.
    assert (step[:3, :3] - sp.eye(3)) ** 2 != sp.zeros(3)
    assert (step[3:, 3:] - 2 * sp.eye(3)) ** 2 != sp.zeros(3)

    def packet_column(mode: int, order: int) -> sp.Matrix:
        poly = iterate(roy_derivative, PSTAR, order)
        poly = iterate(scale_translate, poly, mode)
        return coordinates(poly)

    emitted_labels = ((0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 1))
    emitted = sp.Matrix.hstack(
        *(packet_column(mode, order) for mode, order, _multiplier in emitted_labels)
    )
    assert emitted.rank() == 4

    required_labels = (
        (0, 0, 1),
        (0, 1, 1),
        (0, 2, 1),
        (1, 0, 1),
        (1, 1, 1),
        (1, 2, 1),
    )
    full = sp.Matrix.hstack(
        *(packet_column(mode, order) for mode, order, _multiplier in required_labels)
    )
    expected_full = sp.Matrix(
        [
            [1, 2, 6, 6, 8, 6],
            [2, 6, 0, 8, 6, 0],
            [3, 0, 0, 3, 0, 0],
            [2, 1, 2, 4, 6, 12],
            [-1, 1, 3, 2, 6, 10],
            [1, 1, 1, 2, 2, 2],
        ]
    )
    assert full == expected_full
    assert full.rank() == 6
    assert full.det() == 216
    assert set(required_labels) - set(emitted_labels) == {(0, 2, 1), (1, 2, 1)}


def check_existing_missing_map_contracts() -> None:
    edge_report = (ROOT / "T4-ACTUAL-ROY-EDGE-SAME-OBJECT-ATTACHMENT-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "HNF_TO_ACTUAL_ROY_LABELLED_ALPHA_MAP: NOT_EMITTED" in edge_report

    bridge = (ROOT / "REMBT-CONFLUENT-SCALE-TRANSLATION-SPECTRAL-BRIDGE.md").read_text(
        encoding="utf-8"
    )
    assert "THETA_CONFLUENT_MULTIPLICITY_SUPPLIER: OPEN" in bridge


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FINITE_ACTUAL_MOHP_PROTOTYPE: NOT_CONSTRUCTED",
        "EARLIEST_OBSTRUCTION: POLYNOMIAL_U_COORDINATE_VS_FIXED_INTEGER_STEP",
        "FIXED_STEP_PRODUCTION_COKERNEL: ZERO_FOR_EVERY_INTEGER_STEP",
        "COMMON_MOD2_MARK_IMAGE: ZERO_OR_UNTYPED",
        "MISSING_SOURCE_LABELS: (0,2,1),(1,2,1)",
        "PSTAR_FULL_ROY_TO_ORBIT_CHAIN_MAP_g: NOT_EMITTED",
        "HNF_TO_ACTUAL_ORBIT_LABELLED_MAP_f: NOT_EMITTED",
        "FAILURE_REASON_IS_ONLY_RANK_OR_SMITH_MISMATCH: FALSE",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_fixed_step_type_loss()
    check_actual_orbit_packet()
    check_existing_missing_map_contracts()
    check_report_contract()
    print("T4_FIRST_FINITE_ACTUAL_MOHP_PROTOTYPE_AUDIT=PASS")
    print("ACTUAL_UNIT_STEP_ORBIT_MINPOLY=(X-1)^3(X-2)^3")
    print("EMITTED_PSTAR_PACKET_RANK=4; WITH_K2_RANK=6; DET=216")
    print("FIXED_STEP_PRODUCTION_COKERNEL=0_FOR_ALL_INTEGER_STEPS")
    print("FINITE_ACTUAL_MOHP_PROTOTYPE=NOT_CONSTRUCTED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
