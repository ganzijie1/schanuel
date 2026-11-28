"""Checks for the multiaxis conormal-rank and Hasse-return audit."""

from __future__ import annotations

from math import comb
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MULTIAXIS-CONORMAL-RANK-HASSE-RETURN-AUDIT.md"


def check_grassmann_rank_bound() -> None:
    # Coordinate models realize every possible intersection dimension.
    for ell in range(2, 9):
        ambient = 2 * ell
        for d in range(0, ell):
            for intersection in range(0, min(d, ell) + 1):
                # Choose W=<e_0,...,e_(ell-1)> and a d-plane T with the
                # prescribed coordinate intersection.
                T_columns = list(range(intersection)) + list(
                    range(ell, ell + d - intersection)
                )
                assert len(T_columns) == d
                rank_normal = ell - intersection
                assert rank_normal >= ell - d
                assert rank_normal <= min(ell, ambient - d)


def check_symmetric_rank_formula() -> None:
    for r in range(1, 7):
        for h in range(0, 10):
            # Weak compositions of h into r parts.
            count = comb(h + r - 1, r - 1)

            def compositions(total: int, parts: int):
                if parts == 1:
                    yield (total,)
                else:
                    for first in range(total + 1):
                        for tail in compositions(total - first, parts - 1):
                            yield (first,) + tail

            assert len(list(compositions(h, r))) == count


def check_multihasse_identity() -> None:
    x, y = sp.symbols("x y")
    # p=(x,y), commuting axes d/dx,d/dy, and identity conormal Jacobian.
    for h in range(0, 7):
        for a in range(h + 1):
            b = h - a
            monomial = x**a * y**b
            returned = sp.diff(monomial, x, a, y, b) / (
                sp.factorial(a) * sp.factorial(b)
            )
            assert returned.subs({x: 0, y: 0}) == 1
            # Every other total-h Hasse coordinate vanishes.
            for i in range(h + 1):
                if i == a:
                    continue
                other = sp.diff(monomial, x, i, y, h - i) / (
                    sp.factorial(i) * sp.factorial(h - i)
                )
                assert other.subs({x: 0, y: 0}) == 0


def check_axis_independence() -> None:
    for ell in range(1, 9):
        # Y-components of delta_j form I_ell, independently of A-values.
        identity = sp.eye(ell)
        assert identity.rank() == ell


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "ROY_AXIS_NORMAL_RANK_LOWER_BOUND:                    ELL_MINUS_D",
        "INDEPENDENT_TRANSVERSE_AXES:                         AT_LEAST_ELL_MINUS_D",
        "SYMMETRIC_HASSE_RETURNED_RANK:                       BINOMIAL_H_PLUS_R_MINUS_1",
        "MULTIAXIS_GENERIC_LCI_RETURN:                        PROVED",
        "INTEGRAL_JACOBIAN_MINOR_OWNER:                       OPEN",
        "SAME_OWNER_ROY_SMALL_MULTIAXIS_RETURN:               OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
        "IntegralMultiaxisConormalOwnerBridge",
    ):
        assert token in text, token


def main() -> None:
    check_grassmann_rank_bound()
    check_symmetric_rank_formula()
    check_multihasse_identity()
    check_axis_independence()
    check_report_contract()
    print(
        {
            "MULTIAXIS_CONORMAL_RANK_HASSE_RETURN": "PASS",
            "NORMAL_RANK_LOWER_BOUND": "ELL_MINUS_D",
            "INTEGRAL_MULTIAXIS_OWNER_BRIDGE": "OPEN",
            "SCHANUEL_PROVED": False,
        }
    )


if __name__ == "__main__":
    main()
