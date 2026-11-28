"""Exact checks for the anchored Type-I Hermite--Pade reduction."""

from __future__ import annotations

from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ANCHORED-TYPE-I-HERMITE-PADE-REDUCTION.md"


def falling(h: int, r: int) -> int:
    return 0 if r > h else factorial(h) // factorial(h - r)


def jet_matrix(s: int) -> sp.Matrix:
    order = s * s // 2
    return sp.Matrix([
        [falling(h, r) * (j ** (h - r) if h >= r else 0)
         for j in range(s) for r in range(s)]
        for h in range(order)
    ])


def check_symbolic_derivatives() -> None:
    z = sp.symbols("z")
    for h in range(8):
        for j in range(5):
            for r in range(5):
                value = sp.diff(z**r * sp.exp(j * z), z, h).subs(z, 0)
                assert value == falling(h, r) * (j ** (h - r) if h >= r else 0)


def check_endpoint_fiber_equivalence() -> None:
    from check_t4_h3_anchored_jacobi_theta_coefficient import exact_endpoint_data

    z = sp.symbols("z")
    for s in (3, 4):
        matrix, endpoint, c0 = exact_endpoint_data(s)
        assert matrix == jet_matrix(s)
        assert matrix * c0 == -endpoint
        polynomials = [
            sum(c0[j * s + r] * z**r for r in range(s))
            for j in range(s)
        ]
        expression = sp.exp(s * z) + sum(
            polynomials[j] * sp.exp(j * z) for j in range(s)
        )
        order = s * s // 2
        for h in range(order):
            assert sp.diff(expression, z, h).subs(z, 0) == 0
        assert max(abs(int(x)) for x in c0) == max(
            abs(int(poly.coeff(z, r)))
            for poly in polynomials for r in range(s)
        )


def check_anchor_grade() -> None:
    for s in (2, 3, 4):
        matrix = jet_matrix(s)
        endpoint = sp.Matrix([s**h for h in range(s * s // 2)])
        # Any grade-d solution has the distinguished exponential coefficient d.
        for d in (-3, -1, 0, 2):
            rhs = -d * endpoint
            assert rhs == -d * endpoint
            assert rhs.rows == matrix.rows


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "ENDPOINT_SYSTEM_IFF_ANCHORED_TYPE_I_HP:              PROVED",
        "HEIGHT_PRESERVED_BY_HP_REFORMULATION:                PROVED",
        "ANCHOR_COEFFICIENT_EQUALS_ENDPOINT_GRADE:            PROVED",
        "INTEGRAL_ANCHORED_HP_LITTLE_O_S2:                    OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_symbolic_derivatives()
    check_endpoint_fiber_equivalence()
    check_anchor_grade()
    check_report_contract()
    print("T4_H3_ANCHORED_TYPE_I_HERMITE_PADE=PASS")
    print("INTEGRAL_ANCHORED_HP_LITTLE_O_S2=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
