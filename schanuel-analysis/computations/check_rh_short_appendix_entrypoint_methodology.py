#!/usr/bin/env python3
"""Audit exact coverage of Appendix and public entrypoint methodology."""

from __future__ import annotations

import re
from pathlib import Path


HERE = Path(__file__).resolve()
ANALYSIS = HERE.parents[1]
DOC = ANALYSIS / "RH-SHORT-APPENDIX-ENTRYPOINT-METHODOLOGY.md"
SRC = (
    ANALYSIS.parent
    / "sources"
    / "grh-lean-short"
    / "grh-lean-main"
    / "grh"
    / "src"
)

ENTRYPOINTS = ["New/Main.lean", "Main.lean", "Statements.lean"]


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> None:
    if not DOC.is_file():
        fail(f"missing document: {DOC}")
    if not SRC.is_dir():
        fail(f"missing source root: {SRC}")

    appendix_root = SRC / "New" / "Appendix"
    appendix = sorted(p.relative_to(SRC).as_posix() for p in appendix_root.rglob("*.lean"))
    expected = sorted(appendix + ENTRYPOINTS)
    if len(appendix) != 9:
        fail(f"Appendix inventory changed: expected 9 modules, found {len(appendix)}")
    if len(expected) != 12 or len(set(expected)) != 12:
        fail("expected inventory is not exactly 12 distinct modules")

    missing_paths = [rel for rel in expected if not (SRC / rel).is_file()]
    if missing_paths:
        fail("source paths missing: " + ", ".join(missing_paths))

    text = DOC.read_text(encoding="utf-8")
    coverage = text.split("## 7. Complete module coverage (12/12)", 1)
    if len(coverage) != 2:
        fail("coverage section heading missing")
    coverage_text = coverage[1].split("## 8. Audit verdict", 1)[0]

    absent = [rel for rel in expected if f"`{rel}`" not in coverage_text]
    if absent:
        fail("modules absent from coverage table: " + ", ".join(absent))
    duplicate = [rel for rel in expected if coverage_text.count(f"`{rel}`") != 1]
    if duplicate:
        fail("coverage entries not exactly once: " + ", ".join(duplicate))

    mentioned = sorted(
        set(re.findall(r"`((?:New/Appendix/[^`]+|New/Main\.lean|Main\.lean|Statements\.lean))`", coverage_text))
    )
    extra = sorted(set(mentioned) - set(expected))
    if extra:
        fail("unexpected module paths in coverage table: " + ", ".join(extra))

    anchors = {
        "New/Appendix/DiscreteSeries/MinorSecondOrder.lean": [
            "exists_det_one_add_proj_mul_eq_exp"
        ],
        "New/Appendix/DiscreteSeries/OneMinor.lean": [
            "exists_principalMinor_conj_reducedExp_eq_cexp"
        ],
        "New/Appendix/DiscreteSeries/GaussianShape.lean": [
            "exists_norm_dsCoeff_div_cexp_sub_le"
        ],
        "New/Appendix/DiscreteSeries/Localization.lean": [
            "norm_dsCoeff_pow_four_le",
            "exists_laplaceIntegrand_eq_and_norm_subOnePair_le",
        ],
        "New/Appendix/DiscreteSeries/StationaryPosition.lean": [
            "IsSteep.exists_isStationary"
        ],
        "New/Appendix/DiscreteSeries/Periods.lean": ["IsLaplaceDatum.laplace_method"],
        "New/Appendix/DiscreteSeries/PositionGroup.lean": [
            "IsSteep.exists_volume_le_mul_norm_integral_dsCoeff"
        ],
        "New/Main.lean": ["New.zeros_on_line", "New.zeta_zeros_on_line"],
        "Main.lean": ["riemannHypothesis", "LFunction_ne_zero_of_half_lt_re"],
    }
    for rel, theorem_names in anchors.items():
        source_text = (SRC / rel).read_text(encoding="utf-8")
        for name in theorem_names:
            if name not in source_text:
                fail(f"source theorem anchor missing from {rel}: {name}")
            if name not in text:
                fail(f"document omits theorem anchor: {name}")

    statements = (SRC / "Statements.lean").read_text(encoding="utf-8")
    for definition in [
        "RiemannZetaZerosOnLine",
        "DirichletLNonvanishingRightOfHalf",
        "DirichletLZerosOnLine",
        "PrimitiveDirichletLZerosOnLine",
    ]:
        if not re.search(rf"\bdef\s+{definition}\b", statements):
            fail(f"public statement definition missing: {definition}")
        if definition not in text:
            fail(f"document omits public statement: {definition}")

    for phrase in [
        "Non-transferable boundaries",
        "entrypoint files add no new",
        "remain unchanged",
    ]:
        if phrase not in text:
            fail(f"required boundary phrase missing: {phrase}")

    print(
        "PASS: exactly 9 Appendix modules + 3 entrypoints covered once; "
        "all paths, theorem anchors, public statements, and transfer boundaries verified"
    )


if __name__ == "__main__":
    main()
