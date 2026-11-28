#!/usr/bin/env python3
"""Low-memory fixed-file checker for III2/F14's actual L3 consumer."""

import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
TP = SRC / "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries"
DATA = WORK / "rh-iii2-f14-l3-terminal-consumer.json"
DOC = WORK / "RH-III2-F14-L3-TERMINAL-CONSUMER-AUDIT.md"

NAMES = (
    "LiftLambdaBound.lean",
    "CovolXOfSteps.lean",
    "EventualL3OfCovolume.lean",
    "SummandFunctionalBound.lean",
    "LinkedBundlesL3OfOpen.lean",
    "GeometricWeakTies.lean",
    "TupAllUsedAtPart.lean",
    "RowRRowsOfParts.lean",
    "CountsIrreducibilityConstants.lean",
    "ShapeOf.lean",
    "HefunFunTop.lean",
    "SiegelEisensteinSecondTermHypotheses.lean",
)


def read(path: Path) -> str:
    assert path.is_file(), f"missing fixed source: {path}"
    return path.read_text(encoding="utf-8")


data = json.loads(DATA.read_text(encoding="utf-8"))
assert data["completion_claim"] == "NONE"
assert data["f14_status"] == "NO_GO_TERMINAL_OMISSION"
assert tuple(data["source_files"]) == NAMES

source = {}
for name in NAMES:
    path = TP / name
    raw = path.read_bytes()
    actual_hash = hashlib.sha256(raw).hexdigest()
    assert actual_hash == data["source_files"][name], f"source drift: {name}"
    source[name] = raw.decode("utf-8")

lift = source["LiftLambdaBound.lean"]
for anchor in ("def CovolumeBoundOfX", "EventuallyAtAllPoints Fm", ".L3 (p.N C CH)"):
    assert anchor in lift

assembler = source["CovolXOfSteps.lean"]
for anchor in ("theorem covolX_of_lift_bounds_and_coreLe", "C1 + C2 + 1", "max x0 x1"):
    assert anchor in assembler

transport = source["EventualL3OfCovolume.lean"]
for anchor in ("theorem eventual_L3_of_covolume_alt", "CovolumeBoundOfX", "summandL3Bound"):
    assert anchor in transport

summand = source["SummandFunctionalBound.lean"]
assert "def summandL3Bound" in summand and ".L3" in summand

linked = source["LinkedBundlesL3OfOpen.lean"]
assert "theorem linked_bundles_l3_of_open_alt" in linked
assert "eventual_L3_of_covolume_alt hCov" in linked

weak = source["GeometricWeakTies.lean"]
assert "def CovolumeBoundThirdPlaceSeries" in weak
assert ".L3" in weak

stage = source["TupAllUsedAtPart.lean"]
for anchor in (
    "theorem row_rRows_stage0_alt",
    "hGeo hL3 hFun hMi hKap hDf",
    "row_rRows_of_parts_alt",
    "hMi hKap hDf",
):
    assert anchor in stage

consumer = source["RowRRowsOfParts.lean"]
start = consumer.index("theorem row_rRows_of_parts_alt")
block = consumer[start:]
for anchor in (
    "obtain ⟨hS, hL3, hON, hL6, hFUN, hM, hK, hD⟩ := H",
    "max C1 (max C2",
    "max x1 (max x2",
    "covol := hL3 x hx (l2.trans hle) i",
    "miStar := hM x hx (l7.trans hle) i",
):
    assert anchor in block
for absent in ("Finset.sum", ".card", "m(X)", "ChainCompositionCertificate"):
    assert absent not in block, f"consumer aggregation semantics changed: {absent}"

record = source["CountsIrreducibilityConstants.lean"]
for anchor in (
    "structure IndefiniteRealisationConstantBounds",
    "covol :",
    "miStar :",
):
    assert anchor in record
assert record.index("covol :") < record.index("miStar :")

shape = source["ShapeOf.lean"]
assert "a.covol" in shape and "a.miStar" in shape

hefun = source["HefunFunTop.lean"]
assert "covol := ra.covol" in hefun and "miStar := ra.miStar" in hefun

top = source["SiegelEisensteinSecondTermHypotheses.lean"]
for anchor in (
    "have hL3 :=",
    "linked_bundles_l3_of_open_alt",
    "hypotheses_nonempty_of_unramified_exponents_alt",
):
    assert anchor in top

required = data["chain_composition_certificate"]
assert len(required) == 6
assert set(required.values()) == {"OPEN_ABSENT"}
assert data["proved_boundaries"]["explicit_row_multiplier_on_direct_route"] is False
assert data["proved_boundaries"]["lossless_full_tower_composition"] is False

doc = DOC.read_text(encoding="utf-8")
for anchor in (
    "NO-GO / TERMINAL OMISSION",
    "covol  := hL3",
    "miStar := hM",
    "ChainCompositionCertificate",
    "不能因为 assembler",
):
    assert anchor in doc

print({
    "fixed_source_files_read": len(NAMES),
    "actual_record_consumer_located": True,
    "covol_and_miStar_independent": True,
    "explicit_row_multiplier_on_direct_route": False,
    "chain_certificate_fields_closed": 0,
    "f14_status": data["f14_status"],
    "completion_claim": data["completion_claim"],
    "RH_III2_F14_L3_TERMINAL_CONSUMER_AUDIT": "PASS",
})
