#!/usr/bin/env python3
"""Low-memory audit for the R0/I1 active Landau dependency increment.

This checker pins source artifacts and proof-body anchors. It deliberately
requires compiled, axiom, and VWin-terminal evidence to remain OPEN.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
REPO = Path(r"E:\schanuel\anthropic-rh-grh\lean-source")
DATA = WORK / "computations/rh_r0_i1_active_dependency_increment.json"
DOC = WORK / "RH-R0-I1-ACTIVE-DEPENDENCY-INCREMENTAL-AUDIT.md"
A6_DATA = WORK / "computations/rh_four_ledger_artifact_join_a6.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require(text: str, needles: tuple[str, ...], label: str) -> None:
    missing = [needle for needle in needles if needle not in text]
    assert not missing, f"{label}: missing {missing}"


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    a6 = json.loads(A6_DATA.read_text(encoding="utf-8"))
    doc = DOC.read_text(encoding="utf-8")
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REPO, text=True
    ).strip()
    assert head == data["source_commit"]

    texts: dict[str, str] = {}
    for row in data["source_files"]:
        path = REPO / row["path"]
        assert path.is_file(), path
        assert sha256(path) == row["sha256"], row["path"]
        texts[row["path"]] = path.read_text(encoding="utf-8")

    by_suffix = {Path(path).name: text for path, text in texts.items()}
    require(by_suffix["LevelFamily.lean"], ("level_family :", "Deduction.Gm F y", "Deduction.ZeroFree F"), "paired level adapter")
    require(by_suffix["Window.lean"], ("def HasWindows", "def FormBAt", "def FormB : Prop"), "outer interface")
    require(by_suffix["Imports.lean"], ("theorem UpperTheory.Comparison", "level_family", "Deduction.zeroFree_of_rpow_window F", "(C := 1)", "(\u03b4 := la - 1)", "rw [hG, one_mul]"), "active formB adapter")
    require(by_suffix["ZeroFreeOfRpowWindow.lean"], ("theorem zeroFree_of_rpow_window", "lemmaL F", "windowHyp_of_rpow F"), "rpow consumer")
    require(by_suffix["WindowHypOfRpow.lean"], ("theorem windowHyp_of_rpow", "|C| * \u03b4 * Real.log Y", "Y ^ \u03b7"), "window charge")
    require(by_suffix["lemmaL.lean"], ("theorem lemmaL", "poleData F", "landau_window hP", "windowHypU_of_windowHyp F", "by_cases h1 : 1 \u2264 s.re"), "analytic branch consumer")
    require(by_suffix["poleData.lean"], ("theorem poleData", "PoleData.mk", "hS0 : 0 < S"), "pole supplier")
    require(by_suffix["WindowHypUOfWindowHyp.lean"], ("theorem windowHypU_of_windowHyp", "Real.log Y", "R (Real.exp u)", "Real.exp (\u03b7 * Real.log Y)"), "log adapter")
    require(by_suffix["landauWindow.lean"], ("theorem landau_window", "landau_nearest", "landau_window_contra", "(d + r) / 2"), "nearest-pole consumer")
    require(by_suffix["WindowInequalityOfArtinInputs.lean"], ("theorem zeroFreeOn_of_core", "zeroFreeOn_of_tiedWin", "formB"), "local terminal consumer")
    require(by_suffix["LevelGmLeOnFamilyScales.lean"], ("theorem zeroFreeOn_of_chainTied", "zeroFreeOn_of_core"), "chain-tied adapter")

    assert data["object_key"].endswith("delta=la-1|C=1")
    assert len(data["nodes"]) == 11
    assert len(data["direct_source_edges"]) == 9
    assert len(data["charge_ledgers"]) == 3
    assert all(row["merge_forbidden"] for row in data["charge_ledgers"])
    assert data["compiled_index_membership"]["canonical_release_bound"] is False
    assert data["compiled_index_membership"]["compiled_object_hash"] is None
    a6_formb = next(row for row in a6["rows"] if row["id"] == "R0-formB")
    assert a6_formb["compiled"]["node_id"] == data["compiled_index_membership"]["node_id"]
    assert a6_formb["compiled"]["module_id"] == data["compiled_index_membership"]["module_id"]
    assert a6_formb["source"]["file_sha256"] == next(
        row["sha256"] for row in data["source_files"] if row["path"].endswith("PrimitiveCosets/Imports.lean")
    )
    assert a6_formb["join_status"] == "OPEN"
    layers = data["evidence_layers"]
    assert layers["source"] == "CLOSED_PINNED"
    assert layers["compiled"].startswith("OPEN_")
    assert layers["axiom"].startswith("OPEN_")
    assert layers["terminal_vwin"].startswith("OPEN_")
    assert not any(data["claim_boundary"].values())

    local_olean_root = REPO / ".lake/build/lib/lean/Development/AutomorphicArithmetic"
    local_i1_oleans = list(local_olean_root.glob("DedekindLFunctions/LandauTheorems/*.olean"))
    local_consumer = local_olean_root / "PrimitiveCosets/Imports.olean"
    assert not local_i1_oleans
    assert not local_consumer.is_file()

    for anchor in (
        "supplier--adapter--consumer",
        "paired adapter certificate",
        "consumer-backward slicing",
        "unique-nearest cancellation certificate",
        "OPEN_NO_RELEASE_BOUND_LOCAL_OLEAN",
        "不宣称 RH",
    ):
        assert anchor in doc, anchor

    print({
        "source_files_pinned": len(data["source_files"]),
        "active_nodes": len(data["nodes"]),
        "direct_source_edges": len(data["direct_source_edges"]),
        "charge_ledgers": len(data["charge_ledgers"]),
        "source_semantic_object_slice": "CLOSED_LOCAL",
        "compiled_axiom_vwin_terminal": "OPEN",
        "completion_claim": False,
        "RH_R0_I1_ACTIVE_DEPENDENCY_INCREMENT_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
