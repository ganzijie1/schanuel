#!/usr/bin/env python3
"""Low-memory source and ledger checker for the F13 trace cluster."""

import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
DATA = WORK / "rh-f13-trace-cluster-binding.json"
DOC = WORK / "RH-F13-TRACE-CLUSTER-TYPED-BINDING.md"
A4 = WORK / "rh-active-consumer-slice-a4.json"

FILES = {
    "inputs": SRC / "Formalism/SharpRestriction/GlobalTheoremInputs.lean",
    "link_s": SRC / "Formalism/SharpRestriction/CuspSpanNormBounds/StandingHypothesesHoldFamily.lean",
    "word": SRC / "Formalism/LocalToGlobal/Divisibility/RecBridge.lean",
    "link_mu": SRC / "Formalism/SharpRestriction/AdmissibleParameterJoins/SumLogPrimeFactorsLe.lean",
    "consumer": SRC / "Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean",
    "ii2": SRC / "Formalism/DivisorInequality/DivisorInequalityProofs/BaseLevelBoundsWithCovolumeHolds.lean",
}


def read(key):
    path = FILES[key]
    assert path.is_file(), f"missing source: {path}"
    return path.read_text(encoding="utf-8")


text = {key: read(key) for key in FILES}
data = json.loads(DATA.read_text(encoding="utf-8"))
rows = {row["id"]: row for row in data["rows"]}

assert data["completion_claim"] == "NONE"
assert data["a4_reachable"] is False
assert len(rows) == 10
assert {item["id"] for item in data["terminal_omissions"]} == {"O1", "O2"}
for row in rows.values():
    for field in ("object_key", "family_prefix", "charge_owner", "consumer_occurrence", "evidence_stage", "status"):
        assert row[field]

inputs = text["inputs"]
for anchor in (
    "def LinkS_at",
    "def LinkS",
    "def LinkMu",
    "def LinkDIV_at",
    "def LinkDIV",
    "def LinkDIVt",
    "def GlobalTheoremInputs",
    "LinkG Fm ∧ LinkS Fm C0 ∧ LinkIRR Fm ∧ LinkDIV Fm Cabs CH ∧",
    "LinkMu Fm",
    "def LinkGLOBAL",
    "ChainTied Fm",
):
    assert anchor in inputs

link_s = text["link_s"]
for anchor in (
    "theorem linkS_of_standing_hypotheses",
    "Formalism.MainNotions.LinkS Fm C0",
    "linkS_concl (Fm.L x i)",
):
    assert anchor in link_s

word = text["word"]
for anchor in (
    "def WordFacts",
    "theorem wordFacts_of_face",
    "theorem linkDIV_at_words",
    "theorem linkDIVt_of_rows",
    "(fun u => (P.wordFacts",
    "exact linkDIV_at_words (Fm.L x i)",
):
    assert anchor in word
assert word.index("theorem wordFacts_of_face") < word.index("theorem linkDIV_at_words") < word.index("theorem linkDIVt_of_rows")

link_mu = text["link_mu"]
for anchor in (
    "theorem linkMu_of_linkDIV",
    "exact linkMu Fm (muZero_of_linkDIV Fm h) hF hR hT hG",
):
    assert anchor in link_mu
assert "slope_bounds" not in link_mu

consumer = text["consumer"]
for anchor in (
    "theorem linkGLOBAL_of",
    "obtain ⟨lG, lS, lI, lD, lMu⟩ := hIn",
    "obtain ⟨C1, xN",
    "hSN lG lMu",
    "hLat lD",
    "hFr cPr cCo lS lI lD",
    "obtain ⟨Cd, xD",
    "max Cd 0 + Cc + Cs + C1 + Cl + 6",
):
    assert anchor in consumer

assert "theorem slope_bounds : BoundsMu" in text["ii2"]

a4_text = A4.read_text(encoding="utf-8")
for absent in ("LinkS_at", "LinkS Fm", "LinkDIV", "LinkMu", "GlobalTheoremInputs", "LinkGLOBAL", "ChainTied"):
    assert absent not in a4_text, f"A4 boundary changed: found {absent}"

doc = DOC.read_text(encoding="utf-8")
for anchor in ("O1", "O2", "source-exact", "LinkDIVt", "max Cd 0 + Cc + Cs + C1 + Cl + 6"):
    assert anchor in doc

print({
    "rows": len(rows),
    "ii4_family_binding": True,
    "ii3_family_transformer_binding": True,
    "ii2_slope_bounds_to_linkMu": False,
    "duplicate_charge_on_minimal_chain": False,
    "a4_reachable": False,
    "terminal_omissions": ["O1", "O2"],
    "completion_claim": data["completion_claim"],
    "RH_F13_TRACE_CLUSTER_BINDING": "PASS",
})
