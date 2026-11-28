#!/usr/bin/env python3
"""Low-memory structural/evidence audit for RH end-to-end assembly."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "RH-END-TO-END-ASSEMBLY-SEVEN-ASSET-PACKAGE.md"
EVIDENCE = (
    ROOT / "RH-LEAN-TOP-CHAIN.md",
    ROOT / "RH-LEAN-FINAL-PACKAGE-FIELDS.md",
    ROOT / "RH-LEAN-FULL-AUDIT.md",
    ROOT / "RH-METHODOLOGY-ASSET-REGISTRY.md",
    ROOT / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md",
)


def require(text: str, needles: tuple[str, ...], label: str) -> None:
    missing = [needle for needle in needles if needle not in text]
    if missing:
        raise SystemExit(f"{label}: missing {missing}")


def main() -> None:
    package = PACKAGE.read_text(encoding="utf-8")
    require(package, tuple(f"Asset {i}:" for i in range(1, 8)), "assets")
    require(
        package,
        (
            "CountI/II/III/IV/V/Vs/Z",
            "SumIn + SumOut",
            "PointHV",
            "UpperTheory.EveryCharacter",
            "Formalism.VW.rh_of_every",
            "object-normalization graph",
            "charged in two branches",
            "mathematical_completion_claim=NONE",
        ),
        "assembly-contract",
    )

    evidence = "\n".join(path.read_text(encoding="utf-8") for path in EVIDENCE)
    require(
        evidence,
        (
            "CountII + CountV + CountVs + CountIV  -> SumIn",
            "CountI  + CountZ + CountII + CountIII -> SumOut",
            "PointHV                                -> ThmHV K Ct",
            "UpperTheory.EveryCharacter",
            "Formalism.VW.rh_of_every",
        ),
        "top-chain-evidence",
    )
    print("assets=7/7")
    print("evidence_documents=5/5")
    print("global_object_reconciliation=False")
    print("global_budget_reconciliation=False")
    print("compiled_role_reconciliation=False")
    print("mathematical_completion_claim=NONE")
    print("RH_END_TO_END_ASSEMBLY_AUDIT=PASS")


if __name__ == "__main__":
    main()
