"""Low-memory audit of a fixed minor for actual T2 central transversality.

The structural reductions are exact for every legal B.  The sign loop is a
bounded discovery regression only; it is deliberately not an all-B proof.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import sympy as sp

from t2_boundary_signed_cone import boundary_data
from t2_defect_quotient_minor import missing_coordinate_constraints


def fixed_minor_record(B: int) -> dict:
    pre = boundary_data(B)["pre_defect"]
    constraints, _ = missing_coordinate_constraints(B)
    assert pre.shape == (10, 4) and pre.rank() == 4

    # canonical_subspace puts every observed actual pre-defect plane in this
    # fixed graph chart.  The assertion is part of the finite regression, not
    # a theorem that the chart remains valid for every uncomputed B.
    assert pre[:4, :] == sp.eye(4)
    graph = pre[4:, :]
    left = constraints[:, :4]
    right = constraints[:, 4:]
    pulled = constraints * pre
    assert pulled == left + right * graph

    minor = sp.factor(pulled[:, :2].det())
    a, b = pulled[0, 0], pulled[0, 1]
    c, d = pulled[1, 0], pulled[1, 1]
    assert minor == sp.factor(a * d - b * c)

    ratio_factorization = None
    if a != 0 and b != 0:
        ratio_factorization = sp.factor(a * b * (d / b - c / a))
        assert sp.factor(ratio_factorization - minor) == 0

    return {
        "B": B,
        "parity": "odd" if B % 2 else "even",
        "fixed_chart": True,
        "rank_KU": pulled.rank(),
        "minor_01_sign": sp.sign(minor),
        "minor_01_nonzero": minor != 0,
        "first_row_product_sign": sp.sign(a * b),
        "ratio_gap_sign": sp.sign(d / b - c / a),
        "ratio_factorization_checked": ratio_factorization == minor,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=12)
    args = parser.parse_args()
    assert args.max_B >= 5

    root = Path(__file__).resolve().parents[1]
    report = (root / "T2-ACTUAL-CENTRAL-FIXED-MINOR-TARGET.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "m_B<0",
        "K_B^L+K_B^R X_B",
        "FINITE DISCOVERY ONLY",
        "ALL-B SIGN TARGET: OPEN",
        "fixed minor does not prove itself",
    ):
        assert anchor in report

    records = tuple(fixed_minor_record(B) for B in range(5, args.max_B + 1))
    assert all(record["rank_KU"] == 2 for record in records)
    assert all(record["minor_01_sign"] == -1 for record in records)
    assert all(record["ratio_factorization_checked"] for record in records)
    print({
        "structural_identity": "K_B U_B = K_B^L + K_B^R X_B in the fixed graph chart",
        "sufficient_all_B_target": "m_B=det((K_B U_B)[:,0:2])<0",
        "finite_discovery_records": records,
        "all_B_sign_proved": False,
        "finite_sample_used_as_global_theorem": False,
        "T2_ACTUAL_CENTRAL_FIXED_MINOR_TARGET": "PASS",
    })


if __name__ == "__main__":
    main()
