"""Contract check for the Rubinstein RH v2 methodology audit."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "RUBINSTEIN-RH-V2-METHODOLOGY-SCHANUEL-AUDIT.md"


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "RUBINSTEIN_V2_PAGE_COUNT:                            265",
        "RUBINSTEIN_V2_IS_INDEPENDENT_COMPLETE_PROOF:         FALSE",
        "MAIN_INEQUALITY_M_PROVED_IN_PAPER:                   FALSE",
        "H0_TO_H12_ALL_PROVED_OUTRIGHT_IN_PAPER:              FALSE",
        "ONE_SCALE_ASSEMBLY_GATE:                             H0_TO_H11",
        "UNIFORM_WINDOW_SUPPLY_GATE:                          H12",
        "HEIGHT_TWO_HURWITZ_DIVISIBILITY_PATTERN:              PROVED_IN_LEMNISCATE_MODEL",
        "CURRENT_ROY_OBJECT_HAS_HEIGHT_TWO_FORMAL_GROUP:       NOT_PROVED",
        "THETA_SMALL_FAMILY_SLOPE_FOR_RELATIVE_ORBIT:          OPEN",
        "SAME_MAP_INTEGRAL_METRIC_RANK_IDENTIFICATION:         OPEN",
        "RH_DRAFT_PROVES_DECISIVE_COHOMOLOGY_BOUND_OUTRIGHT:  FALSE",
        "NEW_SCHANUEL_TOOL_TARGET_HEIGHT_TWO_COORDINATE:       SPECIFIED",
        "NEW_SCHANUEL_TOOL_TARGET_FAMILY_MEAN_SLOPE:           SPECIFIED",
        "NEW_SCHANUEL_TOOL_TARGET_WINDOW_SUPPLY:               SPECIFIED",
        "DIRECT_SCHANUEL_GATE_CLOSED_BY_RUBINSTEIN_V2:         FALSE",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker
    print("RUBINSTEIN_RH_V2_METHODOLOGY_SCHANUEL_AUDIT=PASS")
    print("DIRECT_SCHANUEL_GATE_CLOSED=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
