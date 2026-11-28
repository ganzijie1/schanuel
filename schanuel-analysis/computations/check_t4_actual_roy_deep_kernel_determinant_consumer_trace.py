from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def require(path: str, needles: tuple[str, ...]) -> None:
    text = (ROOT / path).read_text(encoding="utf-8")
    missing = [needle for needle in needles if needle not in text]
    if missing:
        raise AssertionError(f"{path}: missing anchors {missing}")


def main() -> None:
    report = "T4-ACTUAL-ROY-DEEP-KERNEL-DETERMINANT-CONSUMER-TRACE-AUDIT.md"
    require(
        report,
        (
            "CURRENT_ACTUAL_CHAIN_RETAINS_COMPLETE_DEEP_KERNEL_DETERMINANT: FALSE",
            "CURRENT_ACTUAL_CHAIN_CONSUMER: SELECTED_ROY_SHORT_R_PLANE",
            "DETERMINANT_BYPASS_DIRECTLY_APPLICABLE_TO_CURRENT_CHAIN: FALSE",
            "VECTOR_EXTENSION_CLASS_OR_EQUIVALENT_DIRECT_CONTROL_REQUIRED: TRUE",
            "FULL_DETERMINANT_ROUTE_LOGICALLY_AVAILABLE_AFTER_REPAIR: TRUE",
            "ROY_TO_T4_BASED_METRIZED_MAP: OPEN",
            "T4_TO_WEIGHTED_T2_BASED_METRIZED_MAP: OPEN",
            "SCHANUEL_PROVED: FALSE",
            "FullAdjacentDeterminantConsumer",
        ),
    )
    require(
        "SCHANUEL-ACTIVE-FRONTIER-2026-11-28.md",
        (
            "ACTUAL ROY-PLANE SMITH TRANSVERSALITY:                  OPEN",
            "same-object consumer which is literally the full determinant",
            "Individual short lifts and paired rank on the actual Roy-short space do not",
        ),
    )
    require(
        "T4-FILTERED-PAIRED-INITIAL-MINOR-ACTUAL-AUDIT.md",
        (
            "rank([R_I;L_I]|S_short)=2q",
            "ACTUAL_ROY_SHORT_SPACE_PAIRED_MINOR:                OPEN",
            "emit 2q integral short vectors",
        ),
    )
    require(
        "T4-ORIGIN-JET-DETERMINANT-LINE-EXTENSION-BYPASS.md",
        (
            "complete deeper kernel",
            "ROY_PAIRED_ANALYTIC_OWNERSHIP_FROM_THIS_IDENTITY:    FALSE",
            "consumer is literally the full determinant line",
        ),
    )
    require(
        "T4-ACTUAL-HIGHER-RANK-CONSUMER-INVENTORY-AUDIT.md",
        (
            "Its source is the one-dimensional determinant line",
            "No based",
            "to `det S_top(B)`",
            "EXISTING_SAME_OBJECT_HIGH_RANK_CONSUMER: NONE",
        ),
    )
    require(
        "SELECTED-ROY-AFREC-T4-SAME-OBJECT-BRIDGE-AUDIT.md",
        (
            "pre-exterior source map alpha_N                              OPEN",
            "lowering and metric transport                                OPEN",
        ),
    )
    require(
        "T2-T4-WEIGHTED-GRAM-SAME-OBJECT-AUDIT.md",
        (
            "no same-object bridge from the all-parity T2 local weighted",
            "G_pull=S_N^T G_T2,N S_N",
        ),
    )
    print("T4_ACTUAL_ROY_DEEP_KERNEL_DETERMINANT_CONSUMER_TRACE=PASS")
    print("CURRENT_CONSUMER=SELECTED_ROY_SHORT_R_PLANE")
    print("COMPLETE_DEEP_KERNEL_DETERMINANT_RETAINED=FALSE")
    print("DETERMINANT_BYPASS_DIRECTLY_APPLICABLE=FALSE")
    print("VECTOR_EXTENSION_CONTROL_OR_EQUIVALENT=REQUIRED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
