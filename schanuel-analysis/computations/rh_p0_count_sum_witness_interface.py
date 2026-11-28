#!/usr/bin/env python3
"""Check the finite CountCert/SumCert G1 interface specification.

This pins source formulas and checks only the record/diagram prototype.  It
does not claim that the proposed records have been implemented or compiled in
Lean, nor that any RH stage is complete.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
DATA = WORK / "computations/rh_p0_count_sum_witness_interface.json"
DOC = WORK / "RH-P0-COUNT-SUM-WITNESS-INTERFACE.md"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["audit_id"] == "RH_P0_COUNT_SUM_WITNESS_INTERFACE"
    boundary = data["claim_boundary"]
    assert boundary == {
        "interface_specified": True,
        "finite_formula_prototype_checked": True,
        "lean_records_implemented": False,
        "lean_compiled": False,
        "g1_certificate_edge_closed": False,
        "rh_proved": False,
    }

    root = Path(data["source_root"])
    texts: dict[str, str] = {}
    for relative, expected in data["source_files"].items():
        path = root / relative
        assert path.is_file(), path
        assert sha256(path) == expected, f"source changed: {relative}"
        texts[relative] = path.read_text(encoding="utf-8")

    counts = next(text for path, text in texts.items() if path.endswith("Counts.lean"))
    layer = next(text for path, text in texts.items() if path.endswith("LayerLe.lean"))
    inside = next(text for path, text in texts.items() if path.endswith("FinalLe.lean"))
    outside = next(text for path, text in texts.items() if path.endswith("SumOut.lean"))
    for needle in (
        "def CountI : Prop :=",
        "def CountShape",
        "def CountII : Prop := CountShape",
        "def CountIII : Prop := CountShape",
        "def CountV : Prop := CountShape",
        "def CountVs : Prop := CountShape",
        "def CountZ : Prop := CountShape",
    ):
        assert needle in counts, needle
    for needle in ("def CountIV : Prop :=", "def SumIn : Prop :=", "def SumOut : Prop :="):
        assert needle in layer, needle
    for needle in (
        "theorem UpperTheory.V.HV.sumIn",
        "obtain ⟨C2, hC2⟩ := hII χ",
        "obtain ⟨C5, hC5⟩ := hV χ",
        "obtain ⟨C6, hC6⟩ := hVs χ",
        "obtain ⟨C4, hC4⟩ := hIV χ (l : ℕ) j hl",
        "set Cm := max C2 (max C5 C6)",
        "C4 + 2 * Cm + 9 + (l : ℕ) * χ.N",
    ):
        assert needle in inside, needle
    for needle in (
        "theorem UpperTheory.V.HV.sumOut",
        "obtain ⟨C1, r₁, r₂, hr₁, hr₂, hI⟩ := hI χ",
        "obtain ⟨CZ, hZ⟩ := hZ χ",
        "obtain ⟨C2, hII⟩ := hII χ",
        "obtain ⟨C3, hIII⟩ := hIII χ",
        "C1 + 3 * max CZ (max C2 C3) + 4",
        "set K := max CZ (max C2 C3)",
    ):
        assert needle in outside, needle

    names = [row["name"] for row in data["interfaces"]]
    assert names == [
        "CountShapeCert",
        "CountICert",
        "CountIVCert",
        "BareSumInCert",
        "BareSumOutCert",
        "AssembledSumInCert",
        "AssembledSumOutCert",
    ]
    assert all(row["sort"] == "Type" for row in data["interfaces"])

    assemblies = {row["id"]: row for row in data["assemblies"]}
    assert set(assemblies) == {"A_IN", "A_OUT"}
    assert assemblies["A_IN"]["output_formula"] == "C_in=C4+2*Cm+9+l*chi.N"
    assert assemblies["A_OUT"]["output_formula"] == "C_out=C1+3*K+4"

    prototypes = {row["id"]: row for row in data["finite_prototypes"]}
    tin = prototypes["TIN"]
    x = tin["inputs"]
    cm = max(x["C2"], x["C5"], x["C6"])
    assert cm == tin["selector"]
    assert x["C4"] + 2 * cm + 9 + x["l"] * x["chiN"] == tin["output"]
    tout = prototypes["TOUT"]
    y = tout["inputs"]
    k = max(y["CZ"], y["C2"], y["C3"])
    assert k == tout["selector"]
    assert y["C1"] + 3 * k + 4 == tout["output"]
    assert tout["preserved"] == {"r1": y["r1"], "r2": y["r2"]}

    laws = data["projection_laws"]
    assert [row["id"] for row in laws] == [f"P{i}" for i in range(1, 10)]
    assert sum(row["status"] == "INTENTIONALLY_ABSENT_NONINVERTIBLE" for row in laws) == 2
    owners = data["cost_owners"]
    assert len(owners) == 7
    assert len({(row["assembly"], row["term"]) for row in owners}) == len(owners)
    assert sum("AGGREGATE_ONCE" in row["mode"] for row in owners) == 2

    suppliers = data["supplier_matrix"]
    assert sum(row["status"] in {"NO_SEMANTIC_SUPPLIER", "NO_LEAN_TERM_SUPPLIER", "NO_SUPPLIER"} for row in suppliers) == 4
    assert any(row["status"] == "AVAILABLE_WITH_CLASSICAL_CHOICE" for row in suppliers)
    assert any(row["status"] == "AVAILABLE_ONLY_AFTER_ENRICHED_ASSEMBLY" for row in suppliers)

    result = data["result"]
    assert result == {
        "minimal_interfaces": 7,
        "assembly_maps_specified": 2,
        "projection_laws": 9,
        "cost_owner_terms": 7,
        "fields_with_no_semantic_supplier": 4,
        "specification_status": "CLOSED_FINITE_SPEC",
        "lean_implementation_status": "OPEN",
        "g1_status": "OPEN_IMPLEMENTATION",
        "completion_claim": False,
    }

    doc = DOC.read_text(encoding="utf-8")
    for needle in (
        "CountShapeCert",
        "AssembledSumInCert",
        "project_i (assemble b) = b_i",
        "C_in = C4 + 2 * Cm + 9 + l * chi.N",
        "C_out = C1 + 3 * K + 4",
        "NO_SUPPLIER",
        "OPEN_IMPLEMENTATION",
        "completion_claim=NONE",
    ):
        assert needle in doc, needle

    print("interfaces=7")
    print("assembly_maps=2")
    print("projection_laws=9")
    print("cost_owner_terms=7")
    print("no_semantic_supplier_fields=4")
    print("specification_status=CLOSED_FINITE_SPEC")
    print("lean_implementation_status=OPEN")
    print("G1=OPEN_IMPLEMENTATION")
    print("completion_claim=NONE")
    print("RH_P0_COUNT_SUM_WITNESS_INTERFACE=PASS")


if __name__ == "__main__":
    main()
