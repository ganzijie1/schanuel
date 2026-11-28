#!/usr/bin/env python3
"""Pinned-file checker for F13 O2 trace-cluster versus A4 route."""

import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
DATA = WORK / "rh-f13-o2-trace-to-a4-route.json"
DOC = WORK / "RH-F13-O2-TRACE-TO-A4-ROUTE-AUDIT.md"
A4 = WORK / "rh-active-consumer-slice-a4.json"

FILES = {
    "alt": SRC / "Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/LinkAlt.lean",
    "bis": SRC / "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LinkAltAltBis.lean",
    "inputs": SRC / "Formalism/SharpRestriction/GlobalTheoremInputs.lean",
    "chain": SRC / "Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean",
    "topmain": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TopMainZj.lean",
    "vwin": SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean",
}


def read(key):
    path = FILES[key]
    assert path.is_file(), f"missing pinned source: {path}"
    return path.read_text(encoding="utf-8")


text = {key: read(key) for key in FILES}
data = json.loads(DATA.read_text(encoding="utf-8"))

assert data["completion_claim"] == "NONE"
assert data["global_absence_claim"] is False
assert data["same_route"] is False
assert data["verdict"] == "distinct_direct_routes_no_recorded_adapter"
assert {item["id"] for item in data["missing_edges"]} == {"M1", "M2"}

for key in ("alt", "bis"):
    source = text[key]
    assert "TuSize Fm → LinkS Fm 3" in source
    assert "theoremS_transport_link_zero (C0 := 3)" in source
    assert "exact lS" in source
assert "theorem GlobalTheory.Top.link_alt :" in text["alt"]
assert "theorem GlobalTheory.Top.link_alt_alt_bis :" in text["bis"]
assert "import Development.AbelianVarietyTheory.Proofs.GlobalInterpolation.LinkAlt" in text["bis"]
assert "exact GlobalTheory.Top.link_alt" not in text["bis"]

inputs = text["inputs"]
for anchor in (
    "def GlobalTheoremInputs",
    "LinkG Fm ∧ LinkS Fm C0 ∧ LinkIRR Fm ∧ LinkDIV Fm Cabs CH ∧",
    "LinkMu Fm",
    "def LinkGLOBAL",
    "GlobalTheoremInputs Fm Cabs CH C0",
    "ChainTied Fm eD eL K cHH eK CL x",
):
    assert anchor in inputs

chain = text["chain"]
for anchor in (
    "def ChainTied",
    "i0 : Fm.Ix x",
    "TiePts Fm x",
    "TieGlobal Fm x",
    "TieLocal Fm x",
    "TieArith Fm x",
):
    assert anchor in chain

vwin = text["vwin"]
for anchor in (
    "theorem UpperTheory.One.vwin_of_row",
    "UpperTheory.GalStar.Row0b fun h rc => UpperTheory.Zero.LLC.IsRecT h rc",
    "UpperTheory.Top.VWin",
    "UpperTheory.One.Join.automorphic_window_of_inputs",
):
    assert anchor in vwin

topmain = text["topmain"]
for anchor in (
    "theorem UpperTheory.One.Join.automorphic_window_of_inputs",
    "UpperTheory.Top.VWin",
    "v_window_of_depth_zero_residual_bc_cm",
):
    assert anchor in topmain

# This is a direct-file route check, not a global textual-absence theorem.
for source in (text["alt"], text["bis"], inputs, chain):
    assert "UpperTheory.One.vwin_of_row" not in source
    assert "automorphic_window_of_inputs" not in source
for source in (vwin, topmain):
    assert "ChainTied" not in source
    assert "LinkGLOBAL" not in source
    assert "GlobalTheoremInputs" not in source

a4 = json.loads(A4.read_text(encoding="utf-8"))
node_names = {node["declaration"] for node in a4["nodes"]}
assert "UpperTheory.One.vwin_of_row" in node_names
for absent in ("GlobalTheory.Top.link_alt", "GlobalTheory.Top.link_alt_alt_bis", "Formalism.MainNotions.ChainTied"):
    assert absent not in node_names

doc = DOC.read_text(encoding="utf-8")
for anchor in ("M1", "M2", "field_compatible_only", "distinct_direct_routes_no_recorded_adapter", "不是全库 absence"):
    assert anchor in doc

print({
    "pinned_source_files": len(FILES),
    "link_alt_parallel_providers": True,
    "linkS_to_bundle": "FIELD_COMPATIBLE_ONLY",
    "linkGLOBAL_to_chainTied": "ACTUAL_DEFINITION_EDGE",
    "chainTied_to_A4_adapter": False,
    "global_absence_claim": False,
    "verdict": data["verdict"],
    "completion_claim": data["completion_claim"],
    "RH_F13_O2_TRACE_TO_A4_ROUTE": "PASS",
})
