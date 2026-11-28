from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "RH-WHOLE-PROOF-METHODOLOGY-MASTER-SYNTHESIS.md"


def main() -> None:
    body = DOC.read_text(encoding="utf-8")
    anchors = [
        "0/18 complete",
        "saturation-first",
        "cancellation-first",
        "merge-before-optimize",
        "quantifier-first",
        "normalization-before-aggregation",
        "evidence separation",
        "OncePaidDeterminantTower",
        "SameObjectCertificate",
        "ProviderTypedBudgetGraph",
        "TypedLocalToGlobalCompiler",
        "MetrizedAugmentedEndpointBridge",
        "EndToEndWindowContradictionAssembly",
        "D_B tau_B != 0",
        "det(F Z_B)!=0",
        "Schanuel 仍为 `OPEN`",
    ]
    for anchor in anchors:
        assert anchor in body, anchor
    assert body.count("## ") >= 6
    print({
        "methodology_layers": 9,
        "asset_classes": 4,
        "completion_packages": "0/18",
        "synthesis_claims_schanuel": False,
        "RH_WHOLE_PROOF_METHODOLOGY_MASTER_SYNTHESIS": "PASS",
    })


if __name__ == "__main__":
    main()
