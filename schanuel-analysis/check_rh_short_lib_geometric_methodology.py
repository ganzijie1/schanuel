#!/usr/bin/env python3
"""Check exhaustive coverage and evidence for the geometric Lib methodology audit."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "sources" / "grh-lean-short" / "grh-lean-main" / "grh"
SRC = ROOT / "src"
MAP = HERE / "RH-SHORT-LIB-SUPPLIER-MAP.json"
AUDIT = HERE / "RH-SHORT-LIB-GEOMETRIC-MODULE-AUDIT.json"
REPORT = HERE / "RH-SHORT-LIB-GEOMETRIC-METHODOLOGY.md"

DOMAINS = {
    "Adelic", "Base", "Cohomology", "DiscreteSeries", "General",
    "GLn", "LocalGL", "SiegelWeil", "Speed", "Weil",
}
EXPECTED_COUNTS = {
    "Adelic": 54, "Base": 1, "Cohomology": 30, "DiscreteSeries": 40,
    "General": 68, "GLn": 13, "LocalGL": 13, "SiegelWeil": 27,
    "Speed": 1, "Weil": 59,
}


def fail(message: str) -> None:
    raise AssertionError(message)


def strip_lean_comments_and_strings(text: str) -> str:
    out = []
    i = 0
    depth = 0
    quoted = False
    while i < len(text):
        if depth:
            if text.startswith("/-", i):
                depth += 1
                i += 2
            elif text.startswith("-/", i):
                depth -= 1
                i += 2
            else:
                i += 1
        elif quoted:
            if text[i] == '"' and (i == 0 or text[i - 1] != "\\"):
                quoted = False
                out.append(" ")
            i += 1
        elif text.startswith("/-", i):
            depth = 1
            i += 2
        elif text.startswith("--", i):
            end = text.find("\n", i)
            i = len(text) if end < 0 else end
        elif text[i] == '"':
            quoted = True
            out.append(" ")
            i += 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def has_token(text: str, token: str) -> bool:
    return re.search(rf"(?<![A-Za-z0-9_']){re.escape(token)}(?![A-Za-z0-9_'])", text) is not None


def clean_consumer(module: str, cache: dict[str, str]) -> str:
    if module not in cache:
        path = SRC / (module.replace(".", "/") + ".lean")
        cache[module] = strip_lean_comments_and_strings(path.read_text(encoding="utf-8"))
    return cache[module]


def main() -> None:
    supplier = json.loads(MAP.read_text(encoding="utf-8"))
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    report = REPORT.read_text(encoding="utf-8")

    expected = [r for r in supplier["records"] if r["domain"] in DOMAINS]
    expected_by_module = {r["module"]: r for r in expected}
    actual = audit["records"]
    actual_by_module = {r["module"]: r for r in actual}

    if audit["schema"] != "rh-short-lib-geometric-module-audit-v1":
        fail("wrong audit schema")
    if len(expected) != 306 or len(actual) != 306:
        fail(f"coverage count mismatch: expected source={len(expected)}, audit={len(actual)}")
    if set(expected_by_module) != set(actual_by_module):
        missing = sorted(set(expected_by_module) - set(actual_by_module))
        extra = sorted(set(actual_by_module) - set(expected_by_module))
        fail(f"module set mismatch; missing={missing}, extra={extra}")
    if len(actual_by_module) != len(actual):
        fail("duplicate module records")

    counts = Counter(r["domain"] for r in actual)
    if dict(sorted(counts.items())) != dict(sorted(EXPECTED_COUNTS.items())):
        fail(f"domain counts mismatch: {counts}")
    lines = sum(r["lines"] for r in actual)
    if lines != 167_984:
        fail(f"line count mismatch: {lines}")
    if audit["summary"]["module_count"] != 306 or audit["summary"]["line_count"] != lines:
        fail("summary totals disagree with records")
    if audit["summary"]["domain_counts"] != EXPECTED_COUNTS:
        fail("summary domain counts disagree")
    if sum(audit["summary"]["family_counts"].values()) != 306:
        fail("family classification is not exhaustive")

    clean_cache: dict[str, str] = {}
    global_edge_count = 0
    modules_with_global_use = 0
    direct_edges = 0
    lexical_direct_edges = 0

    for module, record in actual_by_module.items():
        source = expected_by_module[module]
        for field in ("domain", "path", "title", "lines", "direct_new_consumer_count"):
            if record[field] != source[field]:
                fail(f"{module}: field {field} differs from supplier map")
        if not record["family"]:
            fail(f"{module}: empty family")
        path = ROOT / record["path"]
        text = path.read_text(encoding="utf-8")
        source_lines = text.splitlines()
        if len(source_lines) != record["lines"]:
            fail(f"{module}: current physical line count changed")

        # Every declared item must point to a real source line containing its kind and spelling.
        seen_declarations = set()
        for decl in record["local_declarations"]:
            line_no = decl["line"]
            if not 1 <= line_no <= record["lines"]:
                fail(f"{module}: declaration line out of range: {decl}")
            line = source_lines[line_no - 1]
            if decl["kind"] not in line or decl["source_name"] not in line:
                fail(f"{module}: declaration evidence mismatch at line {line_no}: {decl}")
            seen_declarations.add((decl["kind"], decl["source_name"], decl["line"]))
        if len(record["local_declarations"]) != record["local_declaration_count"]:
            fail(f"{module}: declaration count mismatch")

        direct = record["direct_new_uses"]
        if [u["consumer"] for u in direct] != source["direct_new_consumers"]:
            fail(f"{module}: direct consumers differ from supplier map")
        direct_edges += len(direct)
        for use in direct:
            consumer = use["consumer"]
            cpath = SRC / (consumer.replace(".", "/") + ".lean")
            raw = cpath.read_text(encoding="utf-8")
            if not re.search(rf"(?m)^import\s+{re.escape(module)}\s*$", raw):
                fail(f"{module} -> {consumer}: direct import not present")
            clean = clean_consumer(consumer, clean_cache)
            if use["referenced_local_declarations"]:
                lexical_direct_edges += 1
            for hit in use["referenced_local_declarations"]:
                key = (hit["kind"], hit["source_name"], hit["line"])
                if key not in seen_declarations:
                    fail(f"{module} -> {consumer}: hit is not a local declaration: {hit}")
                if not has_token(clean, hit["name"]):
                    fail(f"{module} -> {consumer}: referenced token absent: {hit['name']}")

        global_uses = record["all_new_unique_identifier_uses"]
        global_edge_count += len(global_uses)
        modules_with_global_use += bool(global_uses)
        for use in global_uses:
            consumer = use["consumer"]
            cpath = SRC / (consumer.replace(".", "/") + ".lean")
            clean = clean_consumer(consumer, clean_cache)
            for hit in use["referenced_unique_local_declarations"]:
                key = (hit["kind"], hit["source_name"], hit["line"])
                if key not in seen_declarations:
                    fail(f"{module} -> {consumer}: global hit is not a local declaration")
                if not has_token(clean, hit["name"]):
                    fail(f"{module} -> {consumer}: global token absent: {hit['name']}")

    summary = audit["summary"]
    if summary["direct_consumer_edges"] != direct_edges:
        fail("direct edge summary mismatch")
    if summary["lexically_referenced_interface_edges"] != lexical_direct_edges:
        fail("lexical direct edge summary mismatch")
    if summary["direct_import_only_edges"] != direct_edges - lexical_direct_edges:
        fail("import-only edge summary mismatch")
    if summary["global_new_consumer_edges"] != global_edge_count:
        fail("global edge summary mismatch")
    if summary["modules_with_global_new_identifier_use"] != modules_with_global_use:
        fail("global module-use summary mismatch")

    required_report_phrases = [
        "**306**", "**167,984**", "Defined:", "Textually consumed:",
        "rallis_inner_product_cosetTerm", "Exchange.seesaw_periods",
        "IsEdgeFamily.petersson_lift_eq_mul_inner_modTransposedLift",
        "Space.jetSeries", "Patching.HasRootChain", "DescentsVanish",
        "card_mul_sum_det_eq_zero_le", "posSemidef_formGram",
        "A typed Schanuel amplifier contract", "Automorphic realization gap",
        "Per-level gain gap", "External-validation gap",
        "This is not a proof of Schanuel's",
    ]
    for phrase in required_report_phrases:
        if phrase not in report:
            fail(f"report missing required phrase: {phrase}")
    for domain, count in EXPECTED_COUNTS.items():
        if f"`{domain}` | {count}" not in report:
            fail(f"report coverage table missing {domain}={count}")

    # Critical transitive consumers must remain present in the machine audit.
    critical = {
        ("Lib.Weil.Seesaw", "New.Determinant.AuxiliaryForms.DiagonalTurns", "seesaw_periods"),
        ("Lib.SiegelWeil.RallisInner.SharpData", "New.Determinant.Norms.AdjointThetaLift", "rallis_inner_product_cosetTerm"),
        ("Lib.General.LinearAlgebra.GramDeterminant", "New.Reduction.Lattices.TwistedLattice", "posSemidef_formGram"),
        ("Lib.Weil.Periods.DescentVanishing", "New.OneLift.FalseLifts.BottomOfTower", "DescentsVanish"),
    }
    observed = set()
    for module, record in actual_by_module.items():
        for use in record["all_new_unique_identifier_uses"]:
            for hit in use["referenced_unique_local_declarations"]:
                observed.add((module, use["consumer"], hit["name"]))
    missing_critical = critical - observed
    if missing_critical:
        fail(f"critical transitive interfaces missing: {sorted(missing_critical)}")

    print(
        "PASS: 306 modules / 167984 lines; "
        f"{direct_edges} direct edges, {global_edge_count} all-New unique-identifier edges"
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise
