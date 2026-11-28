"""Low-memory checker for A2 outer quantifier prefixes on the A4 active spine."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source")
CERT = WORK / "rh-outer-quantifier-prefix-a2.json"
DOC = WORK / "RH-A2-OUTER-QUANTIFIER-PREFIX-AUDIT.md"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def between(text: str, start: str, end: str | None) -> str:
    i = text.index(start)
    j = text.index(end, i + len(start)) if end else len(text)
    return text[i:j]


data = json.loads(CERT.read_text(encoding="utf-8"))
assert data["audit_id"] == "A2_OUTER_QUANTIFIER_PREFIX"
assert data["scope"]["mathematical_completion_claim"] is False

texts: dict[str, str] = {}
for row in data["source_files"]:
    path = SRC / row["path"]
    assert path.is_file(), path
    assert sha256(path) == row["sha256"], path
    texts[row["path"]] = path.read_text(encoding="utf-8")

counts = texts["src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean"]
count_i = between(counts, "def CountI : Prop :=", "def CountShape")
for token in ("\u2200 \u03c7 : PChar", "\u2203 (C r\u2081 r\u2082", "\u2200 h : Host"):
    assert token in count_i
assert count_i.index("\u2200 \u03c7 : PChar") < count_i.index("\u2203 (C r\u2081 r\u2082") < count_i.index("\u2200 h : Host")

count_shape = between(counts, "def CountShape", "def CountII")
for token in ("\u2200 \u03c7 : PChar", "\u2203 C : \u2115", "\u2200 h : Host"):
    assert token in count_shape
assert count_shape.index("\u2200 \u03c7 : PChar") < count_shape.index("\u2203 C : \u2115") < count_shape.index("\u2200 h : Host")
for name in ("CountII", "CountIII", "CountV", "CountVs", "CountZ"):
    assert f"def {name} : Prop := CountShape" in counts

layer = texts["src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/LayerLe.lean"]
count_iv = between(layer, "def CountIV : Prop :=", "def PlusLe")
sum_in_def = between(layer, "def SumIn : Prop :=", "def SumOut")
sum_out_def = between(layer, "def SumOut : Prop :=", "def PointHV")
point_def = between(layer, "def PointHV : Prop :=", None)
for block in (count_iv, sum_in_def):
    q_char = block.index("PChar")
    q_component = block.index("(l :")
    q_exists = block.index("\u2203 C : \u2115")
    q_host = block.index("\u2200 h : Host")
    assert q_char < q_component < q_exists < q_host
for block in (sum_out_def, point_def):
    assert block.index("PChar") < block.index("\u2203 (C r\u2081 r\u2082") < block.index("\u2200 h : Host")

sum_in = texts["src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/FinalLe.lean"]
for anchor in ("theorem UpperTheory.V.HV.sumIn", "obtain \u27e8C2, hC2\u27e9 := hII \u03c7", "obtain \u27e8C4, hC4\u27e9 := hIV \u03c7 (l : \u2115) j hl", "set Cm := max C2 (max C5 C6)"):
    assert anchor in sum_in

sum_out = texts["src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean"]
for anchor in ("theorem UpperTheory.V.HV.sumOut", "obtain \u27e8C1, r\u2081, r\u2082", "set K := max CZ (max C2 C3)"):
    assert anchor in sum_out

point = texts["src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/PointArith.lean"]
for anchor in ("theorem UpperTheory.V.HV.point", "Bchi \u03c7", "\u2203 D : \u2115", "\u2211 l \u2208 Bchi \u03c7, Cl l"):
    assert anchor in point

exists_page = texts["src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean"]
vwin_at = between(exists_page, "def VWinAt", "def VWin :")
for token in ("\u2200 eps", "\u2200 e : \u211d \u2192 \u2115", "\u2203 J : \u211d", "\u2203 X0 : \u211d", "\u2200 X \u2265 X0"):
    assert token in vwin_at
assert vwin_at.index("\u2200 eps") < vwin_at.index("\u2200 e : \u211d \u2192 \u2115") < vwin_at.index("\u2203 J : \u211d") < vwin_at.index("\u2203 X0 : \u211d") < vwin_at.index("\u2200 X \u2265 X0")
assert "def VWin : Prop := \u2200 \u03c8 : PChar, VWinAt \u03c8 401" in exists_page

every = texts["src/Development/AutomorphicArithmetic/CharacterBoxes/EveryCharacter.lean"]
every_def = between(every, "def UpperTheory.EveryCharacter", "theorem UpperTheory.Top.plugAll")
for token in ("\u2200 (N : \u2115)", "DirichletCharacter \u2102 N", "(s : \u2102)"):
    assert token in every_def

main = texts["src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean"]
assert "everyCharacter_of_row" in main and "vwin_of_row h" in main

prefixes = data["canonical_prefixes"]
assert len(prefixes) == 14
assert all(row["status"] == "source_proved" for row in prefixes)
edges = {row["id"]: row for row in data["quantifier_edges"]}
assert edges["Q01"]["verdict"] == "forbidden_unproved"
assert edges["Q02"]["verdict"] == "proved_local_reordering"
assert edges["Q04"]["verdict"] == "forbidden_unproved"
assert edges["Q05"]["verdict"] == "forbidden_unproved"
assert edges["Q06"]["verdict"] == "open"

providers = {row["id"]: row for row in data["finite_aggregation_providers"]}
for key in ("F01", "F02", "F03"):
    assert providers[key]["status"] == "proved" and providers[key]["provider"]
for key in ("F04", "F05", "F06"):
    assert providers[key]["status"] == "open" and providers[key]["provider"] is None

result = data["result"]
assert result["a2_overall"] == "PARTIAL"
assert result["global_character_constant"] == "OPEN"
assert result["global_row_constant"] == "OPEN"
assert result["cover_prefix"] == "OPEN"
assert result["completion_claim"] is False

doc = DOC.read_text(encoding="utf-8")
for anchor in ("forall character -> exists C", "Bchi(character):Finset", "A2_OVERALL=PARTIAL", "completion_claim=NONE"):
    assert anchor in doc

print(f"source_files={len(texts)}")
print(f"canonical_prefixes={len(prefixes)}")
print(f"dependency_edges={len(data['dependency_dag'])}")
print("local_host_uniformity=PASS")
print("finite_component_aggregation=PASS")
print("global_character_constant=OPEN")
print("global_row_constant=OPEN")
print("cover_prefix=OPEN")
print("A2_OVERALL=PARTIAL")
print("completion_claim=NONE")
print("RH_OUTER_QUANTIFIER_PREFIX_AUDIT=PASS")
