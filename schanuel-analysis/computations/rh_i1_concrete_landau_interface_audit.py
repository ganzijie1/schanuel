#!/usr/bin/env python3
"""Structural audit of the active concrete-family Landau adapter.

The script intentionally reads a fixed file manifest.  It distinguishes
proof-body calls from imports and makes no compiled-dependency claim.
"""

from __future__ import annotations

from pathlib import Path


SOURCE = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")

FILES = {
    "interface": SOURCE / "Development/AutomorphicArithmetic/DedekindLFunctions/LandauZeroFreeCriterion.lean",
    "char_family": SOURCE / "Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean",
    "pole": SOURCE / "Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean",
    "window_adapter": SOURCE / "Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypUOfWindowHyp.lean",
    "power_adapter": SOURCE / "Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypOfRpow.lean",
    "lemma": SOURCE / "Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/lemmaL.lean",
    "power_zero_free": SOURCE / "Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ZeroFreeOfRpowWindow.lean",
    "level_family": SOURCE / "Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean",
    "consumer": SOURCE / "Development/AutomorphicArithmetic/PrimitiveCosets/Imports.lean",
    "downstream": SOURCE / "Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean",
    "window": SOURCE / "Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/Window.lean",
}


def require(text: str, needles: list[str], label: str) -> None:
    missing = [needle for needle in needles if needle not in text]
    if missing:
        raise AssertionError(f"{label}: missing {missing}")


def proof_body_after(text: str, theorem: str) -> str:
    marker = f"theorem {theorem}"
    start = text.index(marker)
    body = text[start:]
    if ":=" not in body[:1000]:
        raise AssertionError(f"{theorem}: no visible proof body")
    return body


def main() -> None:
    texts = {name: path.read_text(encoding="utf-8") for name, path in FILES.items()}

    require(
        texts["interface"],
        [
            "structure PoleData",
            "meas :",
            "growth :",
            "laplace :",
            "pos :",
            "diff :",
            "iso :",
            "pole :",
            "def WindowHypU",
            "∀ η : ℝ, 0 < η → ∀ U₀ : ℝ",
            "Real.exp (η * U)",
        ],
        "abstract interface",
    )
    require(
        texts["char_family"],
        ["structure CharFamily", "a_pos : ∀ i, 0 < a i", "def WindowHyp", "def ZeroFree"],
        "concrete family",
    )
    require(
        proof_body_after(texts["pole"], "poleData"),
        ["PoleData.mk", "∑ i, F.a i * C i", "S :=", "(-1 / (", "hS0 : 0 < S"],
        "PoleData supplier",
    )
    require(
        proof_body_after(texts["window_adapter"], "windowHypU_of_windowHyp"),
        [
            "h η hη (Real.exp U₀)",
            "Real.log Y",
            "fun u => R (Real.exp u)",
            "Real.exp (η * Real.log Y)",
        ],
        "WindowHypU supplier",
    )
    require(
        proof_body_after(texts["lemma"], "lemmaL"),
        ["poleData F", "landau_window hP", "windowHypU_of_windowHyp F hδ h"],
        "abstract consumer",
    )
    require(
        proof_body_after(texts["power_zero_free"], "zeroFree_of_rpow_window"),
        ["lemmaL F", "windowHyp_of_rpow F hδ h"],
        "power-window wrapper",
    )
    require(
        proof_body_after(texts["level_family"], "UpperTheory.Comparison₂.level_family"),
        ["Deduction.CharFamily.mk", "Deduction.Gm F y = Λ.Gm y", "Deduction.ZeroFree F θ ↔ Λ.ZeroFreeAbove θ"],
        "level-family adapter",
    )
    consumer_body = proof_body_after(texts["consumer"], "UpperTheory.Comparison₂.formB")
    require(
        consumer_body,
        [
            "level_family Λ",
            "Deduction.zeroFree_of_rpow_window F",
            "(δ := la - 1)",
            "(C := 1)",
            "rw [hG, one_mul]",
        ],
        "active concrete consumer",
    )
    require(
        texts["window"],
        ["def HasWindows", "def FormBAt", "def FormB : Prop := ∀ la : ℝ, 1 < la"],
        "outer quantifiers",
    )
    require(
        proof_body_after(texts["downstream"], "zeroFreeOn_of_core"),
        ["zeroFreeOn_of_tiedWin", "formB Λ"],
        "downstream consumer",
    )

    import_line = "import Development.AutomorphicArithmetic.DedekindLFunctions.LandauTheorems.ZeroFreeOfRpowWindow"
    assert import_line in texts["consumer"]
    assert "Deduction.zeroFree_of_rpow_window F" in consumer_body

    print(
        {
            "fixed_source_files_read": len(FILES),
            "poledata_fields_checked": 7,
            "window_quantifier_transport_checked": True,
            "direct_proof_body_consumer": "UpperTheory.Comparison2.formB",
            "import_only_dependency": False,
            "concrete_window_constant": 1,
            "delta_transport": "la-1",
            "downstream_consumer_checked": "zeroFreeOn_of_core",
            "compiled_dependency_claimed": False,
            "I1_CONCRETE_LANDAU_INTERFACE": "PASS",
        }
    )


if __name__ == "__main__":
    main()
