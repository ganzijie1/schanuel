"""Low-memory source audit for the P0 Count/Sum/PointHV/VWin slice."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
DATA = WORK / "computations" / "rh_p0_count_sum_point_vwin_local_global.json"
DOC = WORK / "RH-P0-COUNT-SUM-POINTHV-VWIN-LOCAL-GLOBAL-AUDIT.md"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


data = json.loads(DATA.read_text(encoding="utf-8"))
assert data["audit_id"] == "RH_P0_COUNT_SUM_POINT_VWIN_LOCAL_GLOBAL"
assert data["claim_boundary"] == {
    "source_level_propositional_chain_closed": True,
    "same_object_certificate_chain_closed": False,
    "bidirectional_return_chain_closed": False,
    "rh_proved_by_this_audit": False,
    "checker_proves_mathematics": False,
}

root = Path(data["source_root"])
texts = {}
for relative, expected_hash in data["source_files"].items():
    path = root / relative
    assert path.is_file(), path
    assert sha256(path) == expected_hash, f"source changed: {relative}"
    texts[relative] = path.read_text(encoding="utf-8")

anchors = {
    "HeightAndVanishing/Counts.lean": ["def CountI : Prop :=", "def CountShape", "def CountV : Prop := CountShape"],
    "HeightAndVanishing/FinalLe.lean": ["theorem UpperTheory.V.HV.sumIn", "set Cm := max C2 (max C5 C6)"],
    "HeightAndVanishing/SumOut.lean": ["theorem UpperTheory.V.HV.sumOut", "choose c hc using", "have hred :=", "Chr.sumBack"],
    "HeightAndVanishing/PointArith.lean": ["theorem UpperTheory.V.HV.point", "Classical.choose (hin", "D : ", "Bchi"],
    "HeightAndVanishing/ThmHV.lean": ["theorem UpperTheory.V.HV.thmHV", "Nat.log l (K.Rl l (Lchi", "have hbig : Host.Big", "rw [hostCond"],
    "HeightAndVanishing/JointWinOfCounts.lean": ["pointHV_of_counts", "jointWin_of_counts", "vwin_of_counts"],
    "PrimeSetBoundDataOfPrimitiveChar.lean": ["def ThmHV", "def JointWin", "theorem jointWin_of"],
    "CMFieldExponentialBounds/AdmissibleOfPageN.lean": ["theorem vwin_of_joint", "VVle.mono"],
    "CharacterBoxes/ExistsPageN.lean": ["def VWinAt", "def VWin : Prop :="]
}
for suffix, needles in anchors.items():
    matches = [text for rel, text in texts.items() if rel.endswith(suffix)]
    assert len(matches) == 1, suffix
    for needle in needles:
        assert needle in matches[0], (suffix, needle)

edges = data["active_edges"]
assert [row["id"] for row in edges] == [f"E{i}" for i in range(1, 8)]
assert all(row["status"] == "PROPOSITIONALLY_CLOSED" for row in edges)
assert all(row["return"] for row in edges)
assert len(data["object_keys"]) == 5
assert len(data["quantifier_ledger"]) == 8
assert all(row["status"] == "SOURCE_PROVED" for row in data["quantifier_ledger"])
assert all(row["status"] == "CLOSED_FORWARD_ONLY" for row in data["finite_returns_and_costs"])

gap = data["first_unclosed_edge"]
assert gap["id"] == "G1" and gap["status"] == "OPEN"
assert "Props" in gap["precise_gap"]
assert "CountCert/SumCert" in gap["exit_certificate"]

methods = data["methodology"]
assert set(methods) == {"new_ideas", "new_paradigms", "new_frameworks", "new_tools"}
assert all(len(rows) >= 2 for rows in methods.values())

result = data["result"]
assert result == {
    "active_edges": 7,
    "propositionally_closed_edges": 7,
    "certificate_closed_edges": 0,
    "explicit_reverse_returns": 0,
    "first_gap": "G1",
    "p0_local_global_same_object": "PARTIAL",
    "completion_claim": False,
}

doc = DOC.read_text(encoding="utf-8")
for needle in ("命题级闭合", "证书级未闭合", "G1", "新思路", "新范式", "新框架", "新工具", "completion_claim=NONE"):
    assert needle in doc, needle

print("source_files=10")
print("active_edges=7")
print("propositionally_closed_edges=7")
print("certificate_closed_edges=0")
print("explicit_reverse_returns=0")
print("first_unclosed_edge=G1")
print("P0_LOCAL_GLOBAL_SAME_OBJECT=PARTIAL")
print("completion_claim=NONE")
print("RH_P0_COUNT_SUM_POINT_VWIN_LOCAL_GLOBAL=PASS")
