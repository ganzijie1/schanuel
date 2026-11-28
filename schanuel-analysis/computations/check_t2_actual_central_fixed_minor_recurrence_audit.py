"""Low-memory checker for the fixed-minor recurrence/interval audit.

The default checks a bounded regression only.  ``--deep`` recomputes the
nine-term parity samples and the exact low-order Ore rank exclusions; it is
still finite evidence and never reports an all-B theorem.
"""

from __future__ import annotations

import argparse
import gc
import re
from pathlib import Path

import sympy as sp

from t2_boundary_signed_cone import boundary_data
from t2_defect_quotient_minor import missing_coordinate_constraints


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-ACTUAL-CENTRAL-FIXED-MINOR-RECURRENCE-AUDIT.md"


def datum(B: int) -> dict[str, object]:
    pre = boundary_data(B)["pre_defect"]
    constraints, _ = missing_coordinate_constraints(B)
    pulled = constraints * pre
    assert pre.shape == (10, 4) and pre[:4, :] == sp.eye(4)
    assert pulled.shape == (2, 4)
    a, b = pulled[0, 0], pulled[0, 1]
    c, d = pulled[1, 0], pulled[1, 1]
    minor = sp.cancel(a * d - b * c)
    gap = sp.cancel(d / b - c / a)
    result: dict[str, object] = {
        "B": B,
        "j": (B + 1) // 2 if B % 2 else B // 2,
        "minor": minor,
        "gap": gap,
    }
    if B >= 6:
        sign = sp.Integer(-1 if B % 2 == 0 else 1)
        A, BB, C, D = sign * a, -sign * b, sign * c, -sign * d
        assert min(A, BB, C, D) > 0
        assert sp.cancel(minor + A * BB * gap) == 0
        result.update({"A": A, "BB": BB, "C": C, "D": D})
    del pre, constraints, pulled
    gc.collect()
    return result


def ore_matrix(values: list[tuple[int, sp.Expr]], order: int, degree: int) -> sp.Matrix:
    rows = []
    for start in range(len(values) - order):
        j = sp.Integer(values[start][0])
        rows.append([
            values[start + shift][1] * j**power
            for shift in range(order + 1)
            for power in range(degree + 1)
        ])
    return sp.Matrix(rows)


def check_intervals(record: dict[str, object]) -> None:
    B, j = int(record["B"]), sp.Integer(record["j"])
    if B < 6:
        return
    left = sp.cancel(record["C"] / record["A"])
    right = sp.cancel(record["D"] / record["BB"])
    if B % 2:
        center = 2 * j**2 - 3 * j
        assert left < center + 1
        assert right > center + 2
    else:
        center = 2 * j * (j + 1)
        assert left < center + sp.Rational(1, 2)
        assert right > center + sp.Rational(3, 4)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--deep", action="store_true")
    args = parser.parse_args()

    text = REPORT.read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", text)
    for anchor in (
        "FINITE CANDIDATE ONLY",
        "first fails at `B=19`",
        "fails at `B=22`",
        "order two and degree two",
        "FixedMinorRiccatiInterval",
        "ALL-B SIGN TARGET: OPEN",
    ):
        assert anchor in flat

    maximum = 22 if args.deep else 12
    records = [datum(B) for B in range(5, maximum + 1)]
    assert all(record["minor"] < 0 for record in records)
    for record in records:
        check_intervals(record)

    deep_result = None
    if args.deep:
        assert len(records) == 18
        # Exact failure boundaries for the tempting center lower bound.
        odd = [record for record in records if int(record["B"]) >= 7 and int(record["B"]) % 2]
        even = [record for record in records if int(record["B"]) % 2 == 0]
        odd_center_sign = [
            sp.sign(sp.cancel(r["C"] / r["A"] - (2 * r["j"]**2 - 3 * r["j"])))
            for r in odd
        ]
        even_center_sign = [
            sp.sign(sp.cancel(r["C"] / r["A"] - 2 * r["j"] * (r["j"] + 1)))
            for r in even
        ]
        assert odd_center_sign[:6] == [1] * 6 and odd_center_sign[6] == -1
        assert even_center_sign[:8] == [1] * 8 and even_center_sign[8] == -1

        boxes = ((1, 0), (1, 1), (1, 2), (1, 3),
                 (2, 0), (2, 1), (3, 0), (4, 0))
        ranks = {}
        for name in ("minor", "gap"):
            for parity in (1, 0):
                values = [(int(r["j"]), r[name]) for r in records if int(r["B"]) % 2 == parity]
                assert len(values) == 9
                for order, degree in boxes:
                    matrix = ore_matrix(values, order, degree)
                    assert matrix.rows >= matrix.cols
                    assert matrix.rank() == matrix.cols
                    ranks[(name, parity, order, degree)] = matrix.cols
        deep_result = {
            "samples_per_parity": 9,
            "full_column_rank_boxes": len(ranks),
            "center_lower_barrier_first_failures": {"odd": 19, "even": 22},
        }

    print({
        "finite_window": (5, maximum),
        "finite_negative_minor": True,
        "parity_positive_normalization_checked": True,
        "candidate_intervals_checked_only_finitely": True,
        "deep_finite_ore_audit": deep_result,
        "all_B_sign_proved": False,
        "T2_FIXED_MINOR_RECURRENCE_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
