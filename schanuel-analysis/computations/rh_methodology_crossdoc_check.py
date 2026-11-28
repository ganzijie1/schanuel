"""Check status anchors across the RH methodology overview documents.

This is a documentation consistency check, not a mathematical proof checker.
"""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

FILES = {
    "registry": ROOT / "RH-METHODOLOGY-ASSET-REGISTRY.md",
    "map": ROOT / "RH-PROOF-METHODOLOGY-PARADIGMS-TOOLS.md",
    "integration": ROOT / "RH-TENSOR-SCHANUEL-INTEGRATION-2026-11-25.md",
    "gap_matrix": ROOT / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md",
}

REQUIRED = {
    "registry": [
        "T1 rational filtered surjectivity",
        "T2 global balanced inverse / metric assembly",
        "T4 BIR-conditional primitive finite-place presentation",
        "T4 arbitrary fixed-prime BIR-1--BIR-7 applicability",
        "T2--T4 same-object CommonRoyCertificate identification",
    ],
    "map": [
        "BIR-1--BIR-7",
        "D_p^{L_p}",
        "CommonRoyCertificate",
    ],
    "integration": [
        "T1 rational filtered surjectivity is closed",
        "T4 primitive integral adjacent presentation and its",
        "applicability to every arbitrary fixed relation prime remains open",
        "CommonRoyCertificate(p,N)",
        "Gate I remains open",
        "not yet mature enough to claim",
    ],
    "gap_matrix": [
        "不是最终定理清单",
        "分析机制",
        "代数/几何结构",
        "局部到整体",
        "定量高度",
        "形式化/Lean 组织",
        "失败模式",
        "可迁移性",
        "迁移边界",
        "E_END_TO_END",
        "不提供任何猜想完成宣称",
    ],
}

FORBIDDEN = {
    "integration": [
        "finite-place ledger are closed for each fixed relation model",
        "T4's finite-place presentation is closed, but",
        "What remains\nis archimedean:",
    ],
}


def main():
    texts = {name: path.read_text(encoding="utf-8") for name, path in FILES.items()}
    missing = [
        (name, anchor)
        for name, anchors in REQUIRED.items()
        for anchor in anchors
        if anchor not in texts[name]
    ]
    stale = [
        (name, phrase)
        for name, phrases in FORBIDDEN.items()
        for phrase in phrases
        if phrase in texts[name]
    ]

    assert not missing, f"missing canonical status anchors: {missing}"
    assert not stale, f"stale status phrases remain: {stale}"

    print(
        {
            "documents_checked": len(FILES),
            "required_anchors_checked": sum(map(len, REQUIRED.values())),
            "stale_phrases_checked": sum(map(len, FORBIDDEN.values())),
            "canonical_status": {
                "RH_whole_methodology": "open",
                "T1_rational": "closed",
                "T2_metric": "open",
                "T3_conservative_finite": "closed",
                "T4_BIR_conditional_finite": "closed_conditionally",
                "T4_arbitrary_fixed_prime_applicability": "open",
                "CommonRoyCertificate": "open",
                "Gate_I": "open",
            },
            "documentation_consistent": True,
        }
    )


if __name__ == "__main__":
    main()
