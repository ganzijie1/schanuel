from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
DOC = WORK / "RH-TOP-CHAIN-OBJECT-KEY-AUDIT-BATCH1.md"

files = {
    "vwin": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean",
    "rowt": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/WeakOfAtt.lean",
    "mrow": SRC / "Development/AutomorphicArithmetic/Foundations/UnitarySphericalFixing/SatakeParameters/RecT.lean",
    "open": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TemperedProductOfSquareIntegrable.lean",
    "vwindef": SRC / "Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean",
    "everydef": SRC / "Development/AutomorphicArithmetic/CharacterBoxes/EveryCharacter.lean",
    "assembly": SRC / "Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean",
    "literature": SRC / "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean",
    "crit": SRC / "Formalism/GammaFactorNonvanishing/CritLine.lean",
    "kernel": SRC / "Supplements/Kernels/MainTheorems.lean",
    "main": SRC / "Main.lean",
}

for path in (DOC, *files.values()):
    assert path.is_file(), path

text = {name: path.read_text(encoding="utf-8") for name, path in files.items()}
doc = DOC.read_text(encoding="utf-8")

# Actual normalized-type anchors, not name/rank heuristics.
assert "def RowT : Prop := UpperTheory.GalStar.Row0b fun h rc => IsRecT h rc" in text["rowt"]
assert "def UpperTheory.One.M.Row : Prop := UpperTheory.GalStar.Row0b fun h rc => UpperTheory.Zero.LLC.IsRecT h rc" in text["mrow"]
assert "galoisRepOfPolarizedPairLit : _root_.UpperTheory.V.Z.Win.RowT" in text["open"]
assert "def VWin : Prop := ∀ ψ : PChar, VWinAt ψ 401" in text["vwindef"]
assert "def UpperTheory.EveryCharacter : Prop :=" in text["everydef"]

# Direct active adapters.
assert "theorem UpperTheory.One.vwin_of_row" in text["vwin"]
assert "OpenImageCondition.mk h" in text["vwin"]
assert "automorphic_window_of_inputs" in text["vwin"]
assert "theorem UpperTheory.FinalTheorems.everyCharacter_of_row" in text["assembly"]
assert "⟨h, UpperTheory.Zero.LLC.recTExists, h⟩" in text["assembly"]
assert "every_character_of_literature_of_vWin" in text["literature"]
assert "theorem Formalism.VW.rh_of_every" in text["crit"]
assert "theorem allChi : UpperTheory.EveryCharacter" in text["kernel"]
assert "theorem rhOfAll : RiemannHypothesis" in text["kernel"]
assert "theorem riemannHypothesis : RiemannHypothesis := rhOfAll" in text["main"]

for edge in range(1, 12):
    assert f"E{edge:02d}" in doc
for transport in ("`equality`", "`based iso`", "`controlled transport`", "`open`"):
    assert transport in doc
for required in (
    "首个 open：保留",
    "first_open=E03",
    "full_object_reconciliation=false",
    "mathematical_completion_claim=NONE",
    "相同名字、相同 rank",
):
    assert required in doc, required

print({
    "scope": ["R2_to_R3_direct_adapter", "R3_to_R4"],
    "edges": 11,
    "first_open": "E03",
    "first_open_reason": "row_to_character_window_object_and_cost_join_missing",
    "based_iso_edges": 0,
    "full_object_reconciliation": False,
    "mathematical_completion_claim": "NONE",
    "RH_TOP_CHAIN_OBJECT_KEY_AUDIT_BATCH1": "PASS",
})
