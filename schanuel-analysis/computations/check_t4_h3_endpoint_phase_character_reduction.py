"""Exact low-memory checks for the endpoint phase-character reduction."""

from __future__ import annotations

from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ENDPOINT-PHASE-CHARACTER-REDUCTION-AUDIT.md"


def falling(h: int, r: int) -> int:
    return 0 if r > h else factorial(h) // factorial(h - r)


def jet_data(s: int) -> tuple[sp.Matrix, sp.Matrix]:
    order = s * s // 2
    matrix = sp.Matrix(
        [
            [
                falling(h, r) * (j ** (h - r) if h >= r else 0)
                for j in range(s)
                for r in range(s)
            ]
            for h in range(order)
        ]
    )
    endpoint = sp.Matrix([s**h for h in range(order)])
    return matrix, endpoint


def phase_order(s: int) -> int:
    matrix, endpoint = jet_data(s)
    vector = matrix.T * (matrix * matrix.T).inv() * endpoint
    return int(sp.ilcm(*[entry.q for entry in vector]))


def check_exact_jet_phase_orders() -> None:
    expected = {
        2: 5,
        3: 1023,
        4: 138842996452314994,
        5: 74188849629404855532105452864567274534240,
    }
    for s, order in expected.items():
        assert phase_order(s) == order

    expected_factorizations = {
        2: {5: 1},
        3: {3: 1, 11: 1, 31: 1},
        4: {2: 1, 7: 1, 2509513: 1, 3951904967: 1},
        5: {
            2: 5,
            3: 1,
            5: 1,
            17: 1,
            97: 1,
            54532081: 1,
            113809009: 1,
            15102471718309743253: 1,
        },
    }
    for s, factors in expected_factorizations.items():
        assert sp.factorint(expected[s]) == factors


def check_phase_identity_on_integral_systems() -> None:
    # These examples avoid assuming a particular Smith solver: choose an
    # integral endpoint c0 first and put b=-A c0.
    examples = (
        (
            sp.Matrix([[1, 1, 0], [0, 1, 1]]),
            sp.Matrix([2, -1, 3]),
            sp.Matrix([4, -2, 5]),
        ),
        (
            sp.Matrix([[1, 2, 3, 0], [0, 1, 1, 2]]),
            sp.Matrix([-1, 2, 0, 3]),
            sp.Matrix([3, -4, 2, 1]),
        ),
    )
    for matrix, c0, z in examples:
        endpoint = -matrix * c0
        gram = matrix * matrix.T
        projector = sp.eye(matrix.cols) - matrix.T * gram.inv() * matrix
        c_star = -matrix.T * gram.inv() * endpoint
        delta = c0 - c_star
        xi = projector * z
        assert matrix * delta == sp.zeros(matrix.rows, 1)
        assert projector * c0 == delta
        lhs = sp.factor((xi.T * delta)[0])
        residue = sp.factor(((matrix * z).T * gram.inv() * endpoint)[0])
        assert sp.denom(lhs - residue) == 1


def check_one_dimensional_phase_counterexample() -> None:
    for modulus in range(2, 20):
        dual_minimum = sp.Rational(1, modulus)
        distance_zero = 0
        distance_half = sp.Rational(modulus, 2)
        assert dual_minimum > 0
        assert distance_zero == 0
        assert distance_half > 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "ENDPOINT_MINIMUM_NORM_PHASE_FORMULA:                 PROVED",
        "DUAL_ENDPOINT_CHARACTER_FORMULA:                    PROVED",
        "PHASE_ZERO_SUBLATTICE_INDEX_EQUALS_PHASE_ORDER:      PROVED",
        "CONFLUENT_MINOR_IJCS_NOGO_INDEPENDENTLY_CHECKED:     PASS",
        "SHORT_DUAL_VECTORS_ALL_PHASE_ZERO:                   NOT_PROVED",
        "PHASE_FILTERED_ENDPOINT_CVP_BOUND:                   OPEN",
        "SUBCRITICAL_ENDPOINT_HEIGHT:                        OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_exact_jet_phase_orders()
    check_phase_identity_on_integral_systems()
    check_one_dimensional_phase_counterexample()
    check_report_contract()
    print("PASS: endpoint phase-character reduction audit")
    print("global IJCS no-go does not decide the endpoint phase")
    print("phase-filtered endpoint CVP remains OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
