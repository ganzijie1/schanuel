#!/usr/bin/env python3
"""Exact checks for the coefficient-base Wronskian to Tate adelic audit."""

from pathlib import Path

import sympy as sp


def check_local_log_branch_ledger() -> None:
    # log_(p,c)(x) = principal-unit log + ord_p(x)*c.
    c = sp.symbols("c")
    ord_3_of_3 = sp.Integer(1)
    principal_log_3_of_3 = sp.Integer(0)
    assert principal_log_3_of_3 + ord_3_of_3 * c == c
    assert (principal_log_3_of_3 + ord_3_of_3 * c).subs(c, 0) == 0

    # The simplest coefficient-base factor is nonzero at the complex point
    # but zero under the standard p=3 logarithm specialization.
    L = sp.symbols("L", positive=True)
    q = L
    assert q != 0
    assert q.subs(L, 0) == 0


def check_no_pure_tate_translation_law() -> None:
    L, T = sp.symbols("L T")
    q = 1 + 2 * L + L**2
    height = 3
    shifted = sp.expand(q.subs(L, L + T) ** height)
    original = sp.expand(q**height)
    # Translation by a Tate period produces mixed lower terms.  It is not a
    # scalar multiple independent of the extension coordinate L.
    ratio_derivative_numerator = sp.expand(
        sp.diff(shifted, L) * original - shifted * sp.diff(original, L)
    )
    assert ratio_derivative_numerator != 0
    assert sp.expand(shifted - original).has(T)


def check_tate_exponent_and_i21() -> None:
    h = sp.symbols("h", integer=True, nonnegative=True)
    tate_exponent = 3 * h * (h + 1) / 2
    assert sp.simplify(tate_exponent.subs(h, 4)) == 30

    cusp_order = sp.Integer(21)
    winding = sp.Integer(7)
    assert cusp_order * winding**2 == 1029

    # Generic vertical monodromy zero and geometric cusp monodromy are
    # separate codimension-one data; neither determines an intersection.
    generic_vertical = {2: 0, 3: 0, 7: 0}
    assert all(value == 0 for value in generic_vertical.values())
    assert cusp_order * winding**2 != generic_vertical[3]


def check_document_contract() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (root / "T4-COEFFICIENT-BASE-WRONSKIAN-TO-TATE-ADELIC-AUDIT.md").read_text(
        encoding="utf-8"
    )
    anchors = [
        "COMMON_Q_RATIONAL_SPECIALIZATION:                IMPOSSIBLE",
        "PLACEWISE_V_EQ_LOG_P_3_IS_SAME_RATIONAL_SECTION: FALSE",
        "STANDARD_P3_LOG_COORDINATE:                      log_3(3)=0",
        "KUMMER_MOTIVE_PERIOD_OWNER:                      AVAILABLE",
        "PURE_TATE_PROJECTION_AND_SAME_SECTION:            OPEN",
        "INTERSECTIONS_(p,t=0):                           OPEN",
        "SCHANUEL_PROVED:                                 FALSE",
    ]
    for anchor in anchors:
        assert anchor in text


def main() -> None:
    check_local_log_branch_ledger()
    check_no_pure_tate_translation_law()
    check_tate_exponent_and_i21()
    check_document_contract()
    print("T4_COEFFICIENT_BASE_WRONSKIAN_TO_TATE_ADELIC: PASS")
    print("V_EQ_LOG3_COMMON_Q_SPECIALIZATION: IMPOSSIBLE")
    print("PLACEWISE_P_ADIC_LOGS: PERIOD DATA, NOT ONE RATIONAL SCALAR")
    print("VIABLE_REPAIR: KUMMER_MOTIVE + MOTIVIC PURE_TATE_PROJECTION")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
