#!/usr/bin/env python3
"""End-to-end coverage audit for all 803 modules in the readable short RH proof."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path


HERE = Path(__file__).resolve()
ROOT = HERE.parents[1]
REPORT = ROOT / "RH-SHORT-803-METHODOLOGY-COVERAGE-AUDIT.md"
MANIFEST_PATH = ROOT / "RH-SHORT-MODULE-MANIFEST.json"
SUPPLIER_PATH = ROOT / "RH-SHORT-LIB-SUPPLIER-MAP.json"
GEOMETRIC_PATH = ROOT / "RH-SHORT-LIB-GEOMETRIC-MODULE-AUDIT.json"

PACKAGE_ZONES = {
    "reduction": {"New/Reduction"},
    "derivative-upper": {"New/Derivatives", "New/UpperBound"},
    "determinant-congruence": {
        "New/Determinant",
        "New/OneLift",
        "New/Congruences",
    },
    "spanning": {"New/Spanning"},
    "appendix-entrypoint": {
        "New/Appendix",
        "New/Main.lean",
        "Main.lean",
        "Statements.lean",
    },
}

ARITHMETIC_DOMAINS = {
    "Analytic",
    "ClassField",
    "CM",
    "Cyclotomic",
    "GaloisRep",
    "PadicComparison",
    "PadicHodge",
    "Shimura",
}
GEOMETRIC_DOMAINS = {
    "Adelic",
    "Base",
    "Cohomology",
    "DiscreteSeries",
    "General",
    "GLn",
    "LocalGL",
    "SiegelWeil",
    "Speed",
    "Weil",
}

EXPECTED = {
    "reduction": (17, 6153),
    "derivative-upper": (78, 47709),
    "determinant-congruence": (110, 73841),
    "spanning": (91, 59251),
    "appendix-entrypoint": (12, 5082),
    "lib-arithmetic": (189, 117104),
    "lib-geometric": (306, 167984),
}

METHODOLOGY_DOCS = [
    "RH-SHORT-REDUCTION-METHODOLOGY.md",
    "RH-SHORT-DERIVATIVE-UPPER-METHODOLOGY.md",
    "RH-SHORT-DETERMINANT-CONGRUENCE-METHODOLOGY.md",
    "RH-SHORT-SPANNING-METHODOLOGY.md",
    "RH-SHORT-APPENDIX-ENTRYPOINT-METHODOLOGY.md",
    "RH-SHORT-LIB-ARITHMETIC-METHODOLOGY.md",
    "RH-SHORT-LIB-GEOMETRIC-METHODOLOGY.md",
]

SUBCHECKERS = [
    "check_rh_short_reduction_methodology.py",
    "check_rh_short_derivative_upper_methodology.py",
    "check_rh_short_determinant_congruence_methodology.py",
    "check_rh_short_spanning_methodology.py",
    "check_rh_short_appendix_entrypoint_methodology.py",
    "check_rh_short_lib_arithmetic_methodology.py",
]


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def load_json(path: Path) -> dict:
    if not path.is_file():
        fail(f"missing JSON authority: {path}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"cannot parse {path.name}: {exc}")


def domain_of(module: str) -> str:
    parts = module.split(".")
    if len(parts) < 2 or parts[0] != "Lib":
        fail(f"malformed Lib module name: {module}")
    return parts[1]


def main() -> None:
    manifest = load_json(MANIFEST_PATH)
    supplier = load_json(SUPPLIER_PATH)
    geometric = load_json(GEOMETRIC_PATH)
    records = manifest.get("records", [])

    if manifest.get("module_count") != 803 or len(records) != 803:
        fail(f"manifest module count is not 803: metadata={manifest.get('module_count')}, records={len(records)}")
    if manifest.get("main_closure_count") != 803:
        fail(f"main closure count is not 803: {manifest.get('main_closure_count')}")
    if manifest.get("line_count") != 477124:
        fail(f"manifest line count is not 477124: {manifest.get('line_count')}")

    names = [record["module"] for record in records]
    paths = [record["path"] for record in records]
    if len(set(names)) != 803:
        fail("manifest contains duplicate module names")
    if len(set(paths)) != 803:
        fail("manifest contains duplicate source paths")
    if sum(record["lines"] for record in records) != 477124:
        fail("record line sum differs from 477124")
    if not all(record.get("in_main_closure") is True for record in records):
        fail("at least one manifest module is outside the Main closure")

    source_root = Path(manifest["repo"])
    missing_sources = [record["path"] for record in records if not (source_root / record["path"]).is_file()]
    if missing_sources:
        fail("manifest source paths missing: " + ", ".join(missing_sources[:10]))

    new_records = [record for record in records if record["path"].startswith("src/New/")]
    lib_records = [record for record in records if record["path"].startswith("src/Lib/")]
    root_records = [record for record in records if record["path"] in {"src/Main.lean", "src/Statements.lean"}]
    if (len(new_records), sum(r["lines"] for r in new_records)) != (306, 191998):
        fail("New total differs from 306 modules / 191998 lines")
    if (len(lib_records), sum(r["lines"] for r in lib_records)) != (495, 285088):
        fail("Lib total differs from 495 modules / 285088 lines")
    if (len(root_records), sum(r["lines"] for r in root_records)) != (2, 38):
        fail("Main+Statements total differs from 2 modules / 38 lines")
    if len(new_records) + len(lib_records) + len(root_records) != 803:
        fail("New/Lib/root namespace classes do not exhaust the manifest")

    supplier_records = supplier.get("records", [])
    supplier_by_module = {record["module"]: record for record in supplier_records}
    if len(supplier_records) != 495 or len(supplier_by_module) != 495:
        fail("Lib supplier map does not contain exactly 495 unique records")
    if set(supplier_by_module) != {record["module"] for record in lib_records}:
        fail("Lib supplier map module set differs from manifest Lib set")
    manifest_by_module = {record["module"]: record for record in records}
    for module, supplier_record in supplier_by_module.items():
        manifest_record = manifest_by_module[module]
        if supplier_record["lines"] != manifest_record["lines"]:
            fail(f"supplier/manifest line mismatch: {module}")
        if supplier_record["domain"] != domain_of(module):
            fail(f"supplier domain does not match explicit module domain: {module}")

    supplier_domains = {record["domain"] for record in supplier_records}
    if ARITHMETIC_DOMAINS & GEOMETRIC_DOMAINS:
        fail("arithmetic and geometric domain sets overlap")
    if ARITHMETIC_DOMAINS | GEOMETRIC_DOMAINS != supplier_domains:
        fail("arithmetic/geometric domains do not exhaust supplier domains")

    assignments: dict[str, list[str]] = defaultdict(list)
    package_records: dict[str, list[dict]] = defaultdict(list)
    for record in records:
        for package, zones in PACKAGE_ZONES.items():
            if record["zone"] in zones:
                assignments[record["module"]].append(package)
        if record["zone"] == "Lib":
            domain = supplier_by_module[record["module"]]["domain"]
            if domain in ARITHMETIC_DOMAINS:
                assignments[record["module"]].append("lib-arithmetic")
            if domain in GEOMETRIC_DOMAINS:
                assignments[record["module"]].append("lib-geometric")

    bad_assignment = {module: packages for module, packages in assignments.items() if len(packages) != 1}
    missing_assignment = [module for module in names if module not in assignments]
    if missing_assignment or bad_assignment:
        fail(f"package partition failure: missing={missing_assignment[:10]}, nonunique={dict(list(bad_assignment.items())[:10])}")
    for record in records:
        package_records[assignments[record["module"]][0]].append(record)

    if set(package_records) != set(EXPECTED):
        fail(f"unexpected package names: {sorted(set(package_records) ^ set(EXPECTED))}")
    for package, expected in EXPECTED.items():
        actual = (len(package_records[package]), sum(r["lines"] for r in package_records[package]))
        if actual != expected:
            fail(f"package total mismatch for {package}: expected={expected}, actual={actual}")
    if sum(value[0] for value in EXPECTED.values()) != 803 or sum(value[1] for value in EXPECTED.values()) != 477124:
        fail("expected package totals do not sum to the repository totals")

    geo_records = geometric.get("records", [])
    geo_by_module = {record["module"]: record for record in geo_records}
    expected_geo = {r["module"] for r in package_records["lib-geometric"]}
    if len(geo_records) != 306 or len(geo_by_module) != 306 or set(geo_by_module) != expected_geo:
        fail("geometric JSON does not cover exactly the 306 geometric Lib modules")
    summary = geometric.get("summary", {})
    if summary.get("module_count") != 306 or summary.get("line_count") != 167984:
        fail("geometric JSON summary totals are incorrect")
    for module, geo_record in geo_by_module.items():
        manifest_record = manifest_by_module[module]
        if geo_record["lines"] != manifest_record["lines"]:
            fail(f"geometric JSON line mismatch: {module}")
        if geo_record["domain"] not in GEOMETRIC_DOMAINS:
            fail(f"geometric JSON has out-of-scope domain: {module}")

    if not REPORT.is_file():
        fail(f"missing total methodology report: {REPORT}")
    report = REPORT.read_text(encoding="utf-8")
    for package, (count, lines) in EXPECTED.items():
        line_text = f"{lines:,}"
        row = re.search(rf"^\| `{re.escape(package)}` \|.*\| {count} \| {re.escape(line_text)} \|", report, re.MULTILINE)
        if not row:
            fail(f"report package row missing or malformed: {package}")
    for phrase in [
        "**803**",
        "**477,124**",
        "`New/*` | **306**",
        "`Lib/*` | **495**",
        "root `Main.lean` + `Statements.lean` | **2**",
        "does **not** prove Schanuel's conjecture",
        "does not change CRC-1 or Gate I",
    ]:
        if phrase not in report:
            fail(f"report semantic/total guard missing: {phrase}")

    for doc_name in METHODOLOGY_DOCS:
        doc_path = ROOT / doc_name
        if not doc_path.is_file() or doc_path.stat().st_size == 0:
            fail(f"missing or empty methodology document: {doc_name}")

    child_results: list[str] = []
    for checker_name in SUBCHECKERS:
        checker = HERE.parent / checker_name
        if not checker.is_file():
            fail(f"missing subchecker: {checker_name}")
        run = subprocess.run(
            [sys.executable, str(checker)],
            cwd=str(ROOT),
            text=True,
            capture_output=True,
            timeout=120,
        )
        output = (run.stdout + run.stderr).strip()
        if run.returncode != 0:
            fail(f"subchecker failed ({checker_name}): {output}")
        if "PASS:" not in output:
            fail(f"subchecker did not emit PASS ({checker_name}): {output}")
        child_results.append(checker_name)

    print(
        "PASS: 803 modules / 477124 lines partitioned exactly once into 7 packages; "
        "New=306, Lib=495, Main+Statements=2; Lib JSON inventories agree; "
        f"all {len(child_results)} subcheckers passed"
    )


if __name__ == "__main__":
    main()
