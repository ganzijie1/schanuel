#!/usr/bin/env python3
"""Build the exhaustive supplier audit used by the geometric methodology report."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "sources" / "grh-lean-short" / "grh-lean-main" / "grh"
SRC = ROOT / "src"
SUPPLIER_MAP = HERE / "RH-SHORT-LIB-SUPPLIER-MAP.json"
OUTPUT = HERE / "RH-SHORT-LIB-GEOMETRIC-MODULE-AUDIT.json"

DOMAINS = {
    "Adelic", "Cohomology", "DiscreteSeries", "General", "GLn",
    "LocalGL", "SiegelWeil", "Weil", "Base", "Speed",
}

DECL_RE = re.compile(
    r"(?m)^\s*(?:@[\[\]\w\s,.:()'\-]+\s*)?"
    r"(?:private\s+|protected\s+|noncomputable\s+|open\s+scoped\s+[^\n]+\s+in\s+)*"
    r"(theorem|lemma|def|abbrev|structure|class|instance)\s+"
    r"(?:\([^\n)]*\)\s*)?([A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*)"
)


def family(record: dict) -> str:
    parts = record["module"].split(".")[2:]
    domain = record["domain"]
    head = parts[0] if parts else domain
    rules = {
        "Adelic": {
            "Adeles": "adelic-local-global",
            "AutomorphicForms": "automorphic-forms-and-periods",
            "Hecke": "hecke-and-class-sums",
            "QuotientMeasure": "quotient-measure-and-unfolding",
            "Reduction": "reduction-lattices-and-volume",
            "TraceFormula": "relative-trace-formula",
            "Unitary": "unitary-forms-and-levels",
            "Witt": "witt-and-iwasawa-geometry",
            "Landherr": "local-global-hermitian-classification",
        },
        "Cohomology": {
            "Etale": "etale-cohomology",
            "Hodge": "hodge-fixed-point-and-cup-product",
            "PointClass": "point-class-and-nonvanishing",
            "ProjectiveLine": "projective-line-and-chern-classes",
            "ProperBaseChange": "proper-base-change",
            "LerayHirsch": "leray-hirsch",
            "SmoothBaseChange": "smooth-base-change",
            "TorsionTheories": "torsion-and-length",
            "WoodsHole": "fixed-point-formula",
        },
        "DiscreteSeries": {
            "Bessel": "bessel-period-analysis",
            "Bruhat": "bruhat-orbit-and-measure-geometry",
            "Character": "characters-formal-degrees-and-multiplicity",
            "FlenstedJensen": "localization-and-square-integrability",
            "Holomorphic": "holomorphic-kernels-and-peaks",
            "Theta": "theta-branching-rules",
        },
        "General": {
            "Algebra": "commutative-algebra-and-length",
            "Analysis": "analytic-estimates-and-fourier",
            "Geometry": "algebraic-geometry",
            "Groups": "groups-characters-and-congruence",
            "LinearAlgebra": "linear-algebra-determinants-and-lattices",
            "Measure": "measure-disintegration-and-operators",
            "NumberTheory": "arithmetic-fields-valuations-and-covolumes",
            "Topology": "topological-infrastructure",
            "Combinatorics": "combinatorial-infrastructure",
        },
        "GLn": {
            "Branching": "branching-and-integral-models",
            "SchurModule": "schur-modules-and-polarisation",
            "Dual": "duality-and-highest-weights",
        },
        "LocalGL": {
            "Green": "green-functions-and-hall-algebra",
            "SphericalChainLemma": "spherical-hecke-chains",
        },
        "SiegelWeil": {
            "Formula": "siegel-weil-formula-and-zero-terms",
            "OneVector": "one-vector-mass-and-quadrics",
            "RallisInner": "rallis-inner-product-and-sharp-data",
            "SingularForms": "singular-fourier-coefficients",
            "Tower": "tower-functional-equation-and-tate-integrals",
            "UnramifiedSeries": "unramified-rallis-series",
            "Mass": "mass-formula",
            "Reproduction": "theta-reproduction",
        },
        "Weil": {
            "CompactLift": "compact-theta-lifts",
            "Construction": "weil-representation-and-theta-jets",
            "DualPair": "dual-pairs-and-theta-kernels",
            "Fock": "fock-model-and-weighted-norms",
            "MixedModel": "mixed-model-and-zero-terms",
            "Periods": "bessel-periods-and-seesaw-unfolding",
            "Unramified": "unramified-hecke-transfer",
            "Lift": "theta-lift-edges",
            "Seesaw": "seesaw-period-transport",
            "TameGaussSum": "local-gauss-sums",
        },
        "Base": {"Base": "foundational-infrastructure"},
        "Speed": {"Speed": "elaboration-infrastructure"},
    }
    return rules.get(domain, {}).get(head, f"{domain.lower()}-other")


def strip_comments_and_strings(text: str) -> str:
    # This is deliberately conservative: remove nested block comments, line comments, and strings.
    out = []
    i = 0
    depth = 0
    in_string = False
    while i < len(text):
        if depth and text.startswith("/-", i):
            depth += 1
            i += 2
        elif depth and text.startswith("-/", i):
            depth -= 1
            i += 2
        elif depth:
            i += 1
        elif in_string and text[i] == '"' and (i == 0 or text[i - 1] != "\\"):
            in_string = False
            out.append(" ")
            i += 1
        elif in_string:
            i += 1
        elif text.startswith("/-", i):
            depth = 1
            i += 2
        elif text.startswith("--", i):
            j = text.find("\n", i)
            i = len(text) if j < 0 else j
        elif text[i] == '"':
            in_string = True
            out.append(" ")
            i += 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def declarations(text: str) -> list[dict]:
    found = []
    for match in DECL_RE.finditer(text):
        line = text.count("\n", 0, match.start(1)) + 1
        full_name = match.group(2)
        found.append({
            "kind": match.group(1),
            "name": full_name.rsplit(".", 1)[-1],
            "source_name": full_name,
            "line": line,
        })
    return found


def consumer_path(module: str) -> Path:
    return SRC / (module.replace(".", "/") + ".lean")


def main() -> None:
    source_map = json.loads(SUPPLIER_MAP.read_text(encoding="utf-8"))
    selected = [r for r in source_map["records"] if r["domain"] in DOMAINS]
    # Attribute a bare identifier only when its terminal declaration name is unique in all of
    # Lib.  This avoids claiming that a common field name came from the wrong supplier module.
    all_lib_decls = []
    for lib_record in source_map["records"]:
        lib_text = (ROOT / lib_record["path"]).read_text(encoding="utf-8")
        all_lib_decls.extend(declarations(lib_text))
    terminal_frequency = Counter(d["name"] for d in all_lib_decls)

    # An inverted token index over the complete New tree also finds transitive consumers: a New
    # file may use a theorem without directly importing its defining Lib module.
    new_token_consumers: dict[str, set[str]] = {}
    for new_path in sorted((SRC / "New").rglob("*.lean")):
        clean = strip_comments_and_strings(new_path.read_text(encoding="utf-8"))
        new_module = ".".join(new_path.relative_to(SRC).with_suffix("").parts)
        for token in set(re.findall(r"[A-Za-z_][A-Za-z0-9_']*", clean)):
            new_token_consumers.setdefault(token, set()).add(new_module)
    records = []
    all_kind_counts: Counter[str] = Counter()
    interface_edge_count = 0
    import_only_edge_count = 0

    for record in selected:
        path = ROOT / record["path"]
        text = path.read_text(encoding="utf-8")
        decls = declarations(text)
        all_kind_counts.update(d["kind"] for d in decls)
        uses = []
        for consumer in record["direct_new_consumers"]:
            cpath = consumer_path(consumer)
            ctext = strip_comments_and_strings(cpath.read_text(encoding="utf-8"))
            hits = []
            for decl in decls:
                name = decl["name"]
                if len(name) < 4 or name in {"main", "inst", "apply", "map"}:
                    continue
                if terminal_frequency[name] != 1:
                    continue
                # Lean consumers commonly open the namespace and use the terminal identifier.
                # Matching a complete identifier token avoids substring matches.
                spelling = name
                count = len(re.findall(
                    rf"(?<![A-Za-z0-9_']){re.escape(spelling)}(?![A-Za-z0-9_'])", ctext
                ))
                if count:
                    hits.append({**decl, "occurrences": count})
            hits.sort(key=lambda x: (-x["occurrences"], x["name"]))
            if hits:
                interface_edge_count += 1
            else:
                import_only_edge_count += 1
            uses.append({
                "consumer": consumer,
                "consumer_path": str(cpath.relative_to(ROOT)).replace("\\", "/"),
                "referenced_local_declarations": hits,
                "classification": "lexically-referenced-interface" if hits else "direct-import-without-uniquely-attributable-local-name-reference",
            })
        global_uses_by_consumer: dict[str, list[dict]] = {}
        for decl in decls:
            name = decl["name"]
            if (len(name) < 4 or name in {"main", "inst", "apply", "map"}
                    or terminal_frequency[name] != 1):
                continue
            for consumer in sorted(new_token_consumers.get(name, set())):
                global_uses_by_consumer.setdefault(consumer, []).append(decl)
        global_uses = [
            {
                "consumer": consumer,
                "referenced_unique_local_declarations": sorted(
                    ds, key=lambda d: (d["line"], d["source_name"])
                ),
            }
            for consumer, ds in sorted(global_uses_by_consumer.items())
        ]
        records.append({
            "module": record["module"],
            "domain": record["domain"],
            "family": family(record),
            "path": record["path"],
            "title": record["title"],
            "lines": record["lines"],
            "local_declaration_count": len(decls),
            "local_declarations": decls,
            "direct_new_consumer_count": record["direct_new_consumer_count"],
            "direct_new_uses": uses,
            "all_new_unique_identifier_uses": global_uses,
            "downstream_new_zones": record["downstream_new_zones"],
        })

    payload = {
        "schema": "rh-short-lib-geometric-module-audit-v1",
        "method": {
            "coverage_authority": "RH-SHORT-LIB-SUPPLIER-MAP.json",
            "scope_domains": sorted(DOMAINS),
            "interface_evidence": "Exact, globally unique Lib declaration identifiers in comment/string-stripped New sources. Direct-import edges and all-New transitive consumers are both recorded. This proves textual interface use, not elaborator-level dependency or independent validation of the mathematical literature.",
            "import_only_meaning": "The direct import edge exists but no globally unique locally declared identifier of length >=4 is textually referenced in that consumer; notation, instances, common-name declarations, or transitive use may remain.",
        },
        "summary": {
            "module_count": len(records),
            "line_count": sum(r["lines"] for r in records),
            "domain_counts": dict(sorted(Counter(r["domain"] for r in records).items())),
            "family_counts": dict(sorted(Counter(r["family"] for r in records).items())),
            "declaration_kind_counts": dict(sorted(all_kind_counts.items())),
            "direct_consumer_edges": sum(len(r["direct_new_uses"]) for r in records),
            "lexically_referenced_interface_edges": interface_edge_count,
            "direct_import_only_edges": import_only_edge_count,
            "modules_with_global_new_identifier_use": sum(
                bool(r["all_new_unique_identifier_uses"]) for r in records
            ),
            "global_new_consumer_edges": sum(
                len(r["all_new_unique_identifier_uses"]) for r in records
            ),
        },
        "records": records,
    }
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT.name}: {len(records)} modules")


if __name__ == "__main__":
    main()
