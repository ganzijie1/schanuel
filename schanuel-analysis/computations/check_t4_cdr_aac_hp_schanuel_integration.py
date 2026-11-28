"""Low-memory contract check for the CDR/AAC/H_p Schanuel integration."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def require(path: str, *markers: str) -> None:
    text = (ROOT / path).read_text(encoding="utf-8")
    for marker in markers:
        assert marker in text, f"{path}: {marker}"


def main() -> None:
    require(
        "T4-H3-CDR-EXACT-CHEBYSHEV-KERNEL-RECURRENCE-AUDIT.md",
        "FULL_JET_SOBLEV_KERNEL_NONNEGATIVE_RECURRENCE:       PROVED",
        "CDR_LOG_UPPER_O_S3_2_POLYLOG:                       OPEN",
    )
    require(
        "T4-H3-ANCHORED-ADELIC-COVERING-EXACT-REDUCTION-AUDIT.md",
        "AAC_REDUCES_TO_CDR_PLUS_DUAL_JET_CODE_GAP:            PROVED",
        "ALL_RANK_REVERSE_MINKOWSKI_SLOPE_ROUTE:               OPEN_SUFFICIENT_ROUTE",
    )
    require(
        "T4-H3-REVERSE-MINKOWSKI-SCHUR-SLOPE-REDUCTION-AUDIT.md",
        "ALL_RANK_SLOPE_BOUND_IMPLIES_SUBCRITICAL_COVERING:    PROVED",
        "JET_ALL_RANK_SCHUR_SLOPE_BOUND:                       OPEN",
    )
    require(
        "T4-HP-EXTERNAL-TRANSVERSALITY-RANK-AUDIT.md",
        "UNQUALIFIED_EXTERNAL_HP_TRANSVERSALITY:            FALSE",
        "ACTUAL_FRONTIER_RELATIVE_RANK_DEFECT_O_q2:         OPEN",
    )
    require(
        "T4-FIXED-GLOBAL-RESOLUTION-HASSE-DESCENT-THEOREM.md",
        "FIXED_GLOBAL_FREE_RESOLUTION_FOR_RELATION_PRIME:       PROVED",
        "ACTUAL_PRODUCTION_LABEL_ATTACHMENT:                     OPEN",
    )
    require(
        "T4-R2-CONDITIONAL-TOTAL-ASSEMBLY-SUFFICIENCY-AUDIT.md",
        "FC and GG and UAR and",
        "SCHANUEL_FROM_FC_AND_GG_ALONE",
    )
    require(
        "T4-CDR-AAC-HP-TO-SCHANUEL-ASSEMBLY-INTEGRATION-AUDIT.md",
        "FC_GG_UAR_ACTUAL_RELATIVE_DROC_IMPLIES_SCHANUEL:      CONDITIONAL",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    print("PASS: CDR/AAC/H_p to Schanuel integration contracts")


if __name__ == "__main__":
    main()
