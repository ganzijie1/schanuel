#!/usr/bin/env python3
"""Coverage and theorem-anchor audit for RH-SHORT-SPANNING-METHODOLOGY.md."""

from __future__ import annotations

import re
from pathlib import Path


HERE = Path(__file__).resolve()
ANALYSIS = HERE.parents[1]
DOC = ANALYSIS / "RH-SHORT-SPANNING-METHODOLOGY.md"
SOURCE = (
    ANALYSIS.parent
    / "sources"
    / "grh-lean-short"
    / "grh-lean-main"
    / "grh"
    / "src"
    / "New"
    / "Spanning"
)


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> None:
    if not DOC.is_file():
        fail(f"missing document: {DOC}")
    if not SOURCE.is_dir():
        fail(f"missing source tree: {SOURCE}")

    text = DOC.read_text(encoding="utf-8")
    modules = sorted(p.relative_to(SOURCE).as_posix() for p in SOURCE.rglob("*.lean"))
    if len(modules) != 91:
        fail(f"source inventory changed: expected 91 modules, found {len(modules)}")

    missing = [m for m in modules if f"`{m}`" not in text]
    if missing:
        fail("modules absent from coverage table: " + ", ".join(missing))

    table_region = text.split("## 5. Complete module coverage (91/91)", 1)[-1].split(
        "## 6. Audit verdict", 1
    )[0]
    duplicates = [m for m in modules if table_region.count(f"`{m}`") != 1]
    if duplicates:
        fail("module entries not exactly once in coverage table: " + ", ".join(duplicates))

    anchors = {
        "SecondMoment/SpanningTheorem.lean": [
            "hasAmplitudeBlocks_scaledPoincare",
            "targetDim_mul_sum_hilbertSchmidtNorm_sq_le",
            "isSpread_goodPoincare",
        ],
        "SecondMoment/FewTranslates.lean": [
            "isSpread_of_second_moment",
            "IsSpread.exists_few_le_finrank_iSup_range",
        ],
        "SecondMoment/PositiveType.lean": ["card_mul_sum_det_eq_zero_le"],
        "Unfolding/MomentBounds.lean": ["sum_secondMoment_le"],
        "Unfolding/Moments.lean": [
            "HasAmplitudeBlocks.hilbertSchmidtNorm_sub_besselTranslate_sq",
            "HasAmplitudeBlocks.sum_hilbertSchmidtNorm_sq_le",
        ],
        "Multiplicities/EqualMultiplicities.lean": [
            "trace_heckeOnGood_eq",
            "charpoly_heckeOnGood_eq",
            "det_heckeOnGood_eq",
            "finrank_goodForms_inf_eigenPart_eq",
            "targetDim_eq_finrank_goodForms_spaceW",
        ],
        "MainTerm/EnergyEstimate.lean": ["linkSecondMoment_isOpenElement_le"],
        "RemainingTerms/BorderedDeterminant.lean": ["HasCellRank.subframeMinor_ne_zero"],
    }
    for rel, names in anchors.items():
        source_text = (SOURCE / rel).read_text(encoding="utf-8")
        for name in names:
            if name not in source_text:
                fail(f"theorem anchor disappeared from {rel}: {name}")
            if name not in text:
                fail(f"document omits theorem anchor {name}")

    downstream = SOURCE.parent / "Reduction" / "ShortAndEnough.lean"
    downstream_text = downstream.read_text(encoding="utf-8")
    if not re.search(r"theorem\s+enough_forms\b", downstream_text):
        fail("downstream enough_forms theorem not found")
    if "enough_forms" not in text:
        fail("document does not follow chain to enough_forms")

    required_phrases = [
        "Ownership ledger",
        "Directly reusable abstract tools",
        "Non-transferable assumptions",
        "does **not** change CRC-1",
    ]
    for phrase in required_phrases:
        if phrase not in text:
            fail(f"missing audit phrase: {phrase}")

    print(
        "PASS: 91/91 modules covered exactly once; theorem chain, ownership, "
        "transfer limits, and downstream enough_forms anchors verified"
    )


if __name__ == "__main__":
    main()
