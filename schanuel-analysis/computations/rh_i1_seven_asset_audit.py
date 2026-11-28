from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
LANDAU = SRC / "Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems"
FILES = {
    "interface": SRC / "Development/AutomorphicArithmetic/DedekindLFunctions/LandauZeroFreeCriterion.lean",
    "tails": LANDAU / "landauTails.lean",
    "ineq": LANDAU / "landauWindowIneq.lean",
    "nearest": LANDAU / "LandauNearest.lean",
    "asym": LANDAU / "LandauPoleAsym.lean",
    "window": LANDAU / "landauWindow.lean",
    "lemma": LANDAU / "lemmaL.lean",
    "power": LANDAU / "ZeroFreeOfRpowWindow.lean",
    "consumer": SRC / "Development/AutomorphicArithmetic/PrimitiveCosets/Imports.lean",
    "downstream": SRC / "Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean",
    "vwin_def": SRC / "Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean",
    "vwin_assembly": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/JointWinOfCounts.lean",
}


def read(name):
    path = FILES[name]
    assert path.is_file(), f"missing source: {path}"
    return path.read_text(encoding="utf-8")


text = {name: read(name) for name in FILES}

for anchor in ("structure PoleData", "def WindowHypU", "∀ η : ℝ, 0 < η → ∀ U₀ : ℝ"):
    assert anchor in text["interface"]
assert "theorem landau_tails" in text["tails"]
assert "theorem landau_window_ineq" in text["ineq"]
for anchor in ("lemma landau_nearest_equi", "theorem landau_nearest"):
    assert anchor in text["nearest"]
for anchor in ("theorem landau_pole_asym_deriv", "theorem landau_pole_asym"):
    assert anchor in text["asym"]
for anchor in ("theorem landau_window_contra", "theorem landau_window_key", "theorem landau_window"):
    assert anchor in text["window"]
assert "landau_window hP" in text["lemma"]
assert "lemmaL F" in text["power"]
assert "Deduction.zeroFree_of_rpow_window F" in text["consumer"]
assert "formB Λ" in text["downstream"]

# I1's output and the final uniform window input are distinct interfaces.
assert "def VWinAt" in text["vwin_def"]
assert "def VWin : Prop := ∀ ψ : PChar, VWinAt ψ 401" in text["vwin_def"]
for anchor in ("ThmBab K 401", "CountI", "CountII", "CountIII", "CountV", "CountZ", ": VWin"):
    assert anchor in text["vwin_assembly"]

package = (WORK / "RH-I1-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
gap = (WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md").read_text(encoding="utf-8")
for heading in ("causal supplier--consumer graph", "object and normalization graph", "quantifier and constant-flow ledger", "reusable interfaces", "cancellation and failure certificates", "applicability boundary", "low-memory formalization boundary"):
    assert heading in package
for anchor in ("16 modules", "44 explicit declarations", "|g|+g<=2R", "d<e", "compiled", "VWin"):
    assert anchor in package
assert "I1 单侧 Landau/极点隔离" in registry
assert "theorem-specific" in gap and "VWin" in gap

print({
    "fixed_source_files": len(FILES),
    "mechanisms": ["kernel-tail", "one-sided-window", "unique-nearest", "principal-part", "base-gap"],
    "active_source_consumer": "formB -> zeroFreeOn_of_core",
    "vwin_constructed_by_i1": False,
    "compiled_closure": False,
    "I1_SEVEN_ASSET_AUDIT": "PASS",
})
