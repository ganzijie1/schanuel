#!/usr/bin/env python3
"""Low-memory evidence checker for A4 ActiveConsumerSliceAudit.

This validates the pinned direct-source slice and its evidence boundaries.  It
does not reconstruct the unavailable external 116M-edge compiled graph and it
does not validate the mathematics of transitive suppliers.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CERTIFICATE = ROOT / "rh-active-consumer-slice-a4.json"
DOCUMENT = ROOT / "RH-A4-ACTIVE-CONSUMER-SLICE-AUDIT.md"
ALLOWED = {"actual_consequence", "constructor_only", "import_only", "open"}
EXPECTED_ROOTS = {
    "UpperTheory.Top.VWin",
    "UpperTheory.EveryCharacter",
    "riemannHypothesis",
    "riemannZeta_eq_zero_re",
    "LFunction_ne_zero_of_half_lt_re",
    "LFunction_eq_zero_re",
    "LFunction_eq_zero_re_of_isPrimitive",
}


def fail(message: str) -> None:
    raise SystemExit(message)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    data = json.loads(CERTIFICATE.read_text(encoding="utf-8"))
    source_root = Path(data["artifact"]["source_root"])

    if data["audit_id"] != "A4_ACTIVE_CONSUMER_SLICE":
        fail("wrong audit id")
    if set(data["roots"]) != EXPECTED_ROOTS:
        fail("root set drift")
    if data["scope"]["full_transitive_minimal_slice_claimed"]:
        fail("certificate overclaims a full transitive minimal slice")
    if data["scope"]["mathematical_completion_claim"]:
        fail("mathematical completion claim is forbidden")

    texts: dict[str, str] = {}
    for entry in data["source_files"]:
        relative = entry["path"]
        path = source_root / relative
        if not path.is_file():
            fail(f"missing source file: {relative}")
        actual_hash = sha256(path)
        if actual_hash != entry["sha256"]:
            fail(f"source hash drift: {relative}")
        texts[relative] = path.read_text(encoding="utf-8")

    nodes = data["nodes"]
    declarations = [node["declaration"] for node in nodes]
    if len(declarations) != len(set(declarations)):
        fail("duplicate declaration in node table")
    if any(node["classification"] not in ALLOWED for node in nodes):
        fail("unknown node classification")

    edges = data["edges"]
    for edge in edges:
        if edge["classification"] not in {"actual_consequence", "constructor_only"}:
            fail(f"invalid active edge class: {edge}")
        source = edge["source"]
        if source not in texts:
            fail(f"edge source is not pinned: {source}")
        if edge["anchor"] not in texts[source]:
            fail(
                f"missing direct proof-body anchor: {edge['consumer']} -> "
                f"{edge['supplier']}"
            )

    active_endpoints = {
        item
        for edge in edges
        for item in (edge["consumer"], edge["supplier"])
        if edge["classification"] == "actual_consequence"
    }
    for node in nodes:
        declaration = node["declaration"]
        role = node["role"]
        classification = node["classification"]
        if classification == "import_only" and declaration in active_endpoints:
            fail(f"import-only declaration credited by active edge: {declaration}")
        if classification == "constructor_only" and declaration in active_endpoints:
            fail(f"constructor-only declaration credited as consequence: {declaration}")
        if (
            classification == "actual_consequence"
            and declaration not in active_endpoints
            and role not in {"export_root", "semantic_root_type", "branch_supplier_frontier"}
        ):
            fail(f"unconnected actual-consequence node: {declaration}")

    for entry in data["import_only_evidence"]:
        source = entry["file"]
        if source not in texts:
            fail(f"unpinned import-only source: {source}")
        if f"import {entry['import']}" not in texts[source]:
            fail(f"missing import-only evidence: {entry['import']}")

    result = data["result"]
    if result["source_direct_slice"] != "PASS":
        fail("direct source slice is not marked PASS")
    if result["per_node_compiled_join"] != "OPEN":
        fail("compiled join must remain OPEN without the exact local edge table")
    if result["field_projection_census"] != "OPEN":
        fail("field projection census must remain OPEN")
    if result["a4_overall"] != "PARTIAL" or result["completion_claim"]:
        fail("A4 boundary drift")

    document = DOCUMENT.read_text(encoding="utf-8")
    for anchor in (
        "actual_consequence",
        "constructor_only",
        "import_only",
        "open",
        "A4_OVERALL=PARTIAL",
        "completion_claim=NONE",
    ):
        if anchor not in document:
            fail(f"document missing boundary anchor: {anchor}")

    counts = {kind: 0 for kind in sorted(ALLOWED)}
    for node in nodes:
        counts[node["classification"]] += 1
    print(f"roots={len(data['roots'])}/7")
    print(f"pinned_source_files={len(data['source_files'])}")
    print(f"nodes={len(nodes)} edges={len(edges)}")
    for kind, count in counts.items():
        print(f"{kind}={count}")
    print("source_direct_slice=PASS")
    print("per_node_compiled_join=OPEN")
    print("field_projection_census=OPEN")
    print("A4_OVERALL=PARTIAL")
    print("completion_claim=NONE")
    print("RH_ACTIVE_CONSUMER_SLICE_AUDIT=PASS")


if __name__ == "__main__":
    main()
