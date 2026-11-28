#!/usr/bin/env python3
"""Low-memory structural checker for the RH transfer-mechanism catalog."""

import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
DOC = WORK / "RH-TO-TRANSCENDENCE-MECHANISM-CATALOG.md"
DATA = WORK / "computations/rh_to_transcendence_mechanisms.json"


data = json.loads(DATA.read_text(encoding="utf-8"))
doc = DOC.read_text(encoding="utf-8")

assert data["completion_claim"] is False
assert data["not_a_gap_matrix"] is True
assert data["result"]["schanuel_proof_claim"] is False
assert data["result"]["rh_full_tower_claim"] is False

mechanisms = data["mechanisms"]
expected_ids = ["LGC", "DGL", "OPT", "WSC", "CCC", "FCO"]
assert [item["id"] for item in mechanisms] == expected_ids
assert data["composition_order"] == ["LGC", "WSC", "CCC", "DGL", "FCO", "OPT"]

required = {
    "id", "category", "rh_chain", "interface", "transfer_assumptions",
    "schanuel_consumer", "failure_certificate", "maturity", "evidence",
}
allowed_maturity = {"MATURE_RH_CORE", "PARTIAL_COMPOSITION", "CONDITIONAL_TRANSFER"}
for item in mechanisms:
    assert required <= set(item), (item["id"], required - set(item))
    assert item["maturity"] in allowed_maturity
    assert item["transfer_assumptions"]
    assert item["failure_certificate"]
    assert item["schanuel_consumer"]
    for relative in item["evidence"]:
        path = WORK / relative
        assert path.is_file(), f"missing evidence: {relative}"

for anchor in (
    "不是 RH 结论摘要",
    "不是 `RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md`",
    "类比、同秩、同 Smith 因子或数值实验均不算桥",
    "## 1. LGC",
    "## 2. DGL",
    "## 3. OPT",
    "## 4. WSC",
    "## 5. CCC",
    "## 6. FCO",
    "ChainCompositionCertificate",
    "当前材料不允许\n宣称 Schanuel 猜想已证明",
):
    assert anchor in doc, anchor

# The catalog must preserve the strongest negative evidence instead of turning
# the transferable abstraction into a completion claim.
opt = next(item for item in mechanisms if item["id"] == "OPT")
assert opt["maturity"] == "PARTIAL_COMPOSITION"
assert "all six" in opt["failure_certificate"]
wsc = next(item for item in mechanisms if item["id"] == "WSC")
assert wsc["maturity"] == "CONDITIONAL_TRANSFER"
assert "analytic window" in wsc["failure_certificate"]

source_docs = {
    "II1": (WORK / "RH-II1-WHOLE-METHODOLOGY-AUDIT.md").read_text(encoding="utf-8"),
    "II2": (WORK / "RH-II2-SLOPE-DETERMINANT-METHODOLOGY.md").read_text(encoding="utf-8"),
    "F14": (WORK / "RH-III2-F14-L3-TERMINAL-CONSUMER-AUDIT.md").read_text(encoding="utf-8"),
    "OPT": (WORK / "ONCE-PAID-DETERMINANT-TOWER-THEOREM.md").read_text(encoding="utf-8"),
}
for text, anchors in (
    (source_docs["II1"], ("FiniteDivisorShift", "ValuationToDualContainment")),
    (source_docs["II2"], ("lemmaRb", "dual_polygon_identity", "slope_bounds")),
    (source_docs["F14"], ("covol  := hL3", "miStar := hM", "OPEN / ABSENT")),
    (source_docs["OPT"], ("DET-COCYCLE", "JOINT-ENERGY", "OncePaidDeterminantTower theorem")),
):
    for anchor in anchors:
        assert anchor in text, anchor

counts = {status: 0 for status in allowed_maturity}
for item in mechanisms:
    counts[item["maturity"]] += 1

print({
    "mechanisms": len(mechanisms),
    "categories": [item["category"] for item in mechanisms],
    "maturity_counts": counts,
    "source_anchor_checks": 11,
    "gap_matrix_duplicated": False,
    "schanuel_proof_claim": False,
    "RH_TO_TRANSCENDENCE_MECHANISMS_AUDIT": "PASS",
})
