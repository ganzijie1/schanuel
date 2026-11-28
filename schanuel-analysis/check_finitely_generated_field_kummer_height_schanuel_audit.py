"""Structural checks for the finitely-generated-field/Kummer height audit.

This checker verifies document anchors and two elementary obstruction examples.
It does not verify external theorems or prove any transcendence statement.
"""

from __future__ import annotations

import cmath
import math
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPORT = HERE / "FINITELY-GENERATED-FIELD-KUMMER-HEIGHT-SCHANUEL-AUDIT.md"


def check_report_anchors(text: str) -> None:
    required = [
        "does not prove Schanuel's conjecture",
        "Proposition 1.2",
        "Theorem 2.4",
        "injective on `R^*`",
        "2*pi*i*Z^n",
        "base-field mismatch",
        "https://arxiv.org/abs/math/9809016",
        "https://www.maia.ub.edu/~sombra/publications/FG_Fields/FG_Fields.pdf",
        "https://www.numdam.org/item/ASNSP_2007_5_6_4_561_0/",
        "https://www.numdam.org/articles/10.5802/pmb.51/",
    ]
    missing = [item for item in required if item not in text]
    assert not missing, f"missing report anchors: {missing}"


def check_branch_invariance() -> None:
    t = [0.7 + 0.2j, -1.1 + 0.4j]
    k = [3, -2]
    a = [2, 1]
    shifted = [value + 2j * math.pi * turn for value, turn in zip(t, k)]

    for before, after in zip(t, shifted):
        assert abs(cmath.exp(before) - cmath.exp(after)) < 1e-12

    linear_shift = sum(c * (after - before) for c, before, after in zip(a, t, shifted))
    expected = 2j * math.pi * sum(c * turn for c, turn in zip(a, k))
    assert abs(linear_shift - expected) < 1e-12
    assert abs(linear_shift) > 1.0


def check_bad_specialization_example() -> None:
    # The nonzero polynomial u - 1 becomes zero at the special value u = 1.
    generic_coefficients = (-1, 1)
    assert generic_coefficients != (0, 0)
    u = 1
    specialized_value = generic_coefficients[0] + generic_coefficients[1] * u
    assert specialized_value == 0


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    check_report_anchors(text)
    check_branch_invariance()
    check_bad_specialization_example()
    print("PASS: report anchors, branch invariance, and bad-specialization example")


if __name__ == "__main__":
    main()
