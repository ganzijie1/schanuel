from __future__ import annotations

import json
import re
from collections import Counter, defaultdict, deque
from pathlib import Path


ANALYSIS = Path(__file__).resolve().parents[1]
REPO = ANALYSIS.parent / "sources" / "grh-lean-short" / "grh-lean-main" / "grh"
SRC = REPO / "src"
OUT_JSON = ANALYSIS / "RH-SHORT-MODULE-MANIFEST.json"
OUT_MD = ANALYSIS / "RH-SHORT-MODULE-MANIFEST.md"

IMPORT_RE = re.compile(r"^import\s+([^\s]+)", re.MULTILINE)
DECL_RE = re.compile(
    r"^(?:private\s+|protected\s+|noncomputable\s+|open scoped .*? in\s+)?"
    r"(theorem|lemma|def|abbrev|structure|class|instance)\s+([^\s:{(\[]+)",
    re.MULTILINE,
)
TITLE_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)


def module_name(path: Path) -> str:
    return path.relative_to(SRC).with_suffix("").as_posix().replace("/", ".")


def zone(path: Path) -> str:
    parts = path.relative_to(SRC).parts
    if parts[0] == "New" and len(parts) > 1:
        return f"New/{parts[1]}"
    return parts[0]


def local_import_name(name: str, modules: set[str]) -> str | None:
    return name if name in modules else None


def main() -> None:
    paths = sorted(SRC.rglob("*.lean"))
    modules = {module_name(path) for path in paths}
    records: list[dict[str, object]] = []
    imports_by_module: dict[str, list[str]] = {}

    for path in paths:
        text = path.read_text(encoding="utf-8", errors="replace")
        imports = IMPORT_RE.findall(text)
        local_imports = [
            imp for imp in imports if local_import_name(imp, modules) is not None
        ]
        declarations = [
            {"kind": kind, "name": name} for kind, name in DECL_RE.findall(text)
        ]
        title_match = TITLE_RE.search(text)
        mod = module_name(path)
        imports_by_module[mod] = local_imports
        records.append(
            {
                "module": mod,
                "path": path.relative_to(REPO).as_posix(),
                "zone": zone(path),
                "lines": len(text.splitlines()),
                "nonblank_lines": sum(bool(line.strip()) for line in text.splitlines()),
                "title": title_match.group(1).strip() if title_match else "",
                "imports": imports,
                "local_imports": local_imports,
                "declarations": declarations,
            }
        )

    # The local transitive import closure of Main is the authoritative proof closure.
    roots = [name for name in ("Main", "Statements") if name in modules]
    closure: set[str] = set()
    queue = deque(roots)
    while queue:
        mod = queue.popleft()
        if mod in closure:
            continue
        closure.add(mod)
        queue.extend(imports_by_module.get(mod, ()))

    reverse: dict[str, list[str]] = defaultdict(list)
    for mod, imports in imports_by_module.items():
        for imp in imports:
            reverse[imp].append(mod)

    for record in records:
        mod = str(record["module"])
        record["in_main_closure"] = mod in closure
        record["local_reverse_import_count"] = len(reverse[mod])

    zone_counts = Counter(str(record["zone"]) for record in records)
    zone_lines = Counter()
    for record in records:
        zone_lines[str(record["zone"])] += int(record["lines"])

    payload = {
        "repo": str(REPO),
        "module_count": len(records),
        "main_closure_count": len(closure),
        "line_count": sum(int(record["lines"]) for record in records),
        "zone_counts": dict(sorted(zone_counts.items())),
        "zone_lines": dict(sorted(zone_lines.items())),
        "roots": roots,
        "records": records,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=True), encoding="utf-8")

    lines = [
        "# RH short readable proof: complete module manifest",
        "",
        "Generated from the checked-out readable short proof.  This is a coverage index,",
        "not a mathematical correctness claim.",
        "",
        "```text",
        f"local Lean modules: {payload['module_count']}",
        f"local source lines: {payload['line_count']}",
        f"modules in Main/Statements import closure: {payload['main_closure_count']}",
        "```",
        "",
        "| zone | modules | source lines |",
        "|---|---:|---:|",
    ]
    for name in sorted(zone_counts):
        lines.append(f"| `{name}` | {zone_counts[name]} | {zone_lines[name]} |")
    lines.extend(
        [
            "",
            "The JSON companion records every path, title, import, local import,",
            "top-level declaration detected by the indexer, reverse-import count and",
            "membership in the final theorem import closure.",
            "",
            "## Coverage rule",
            "",
            "A methodology package is complete only when every module in its assigned zone",
            "is classified as one of: load-bearing theorem, typed infrastructure, external",
            "supplier, finite/computational helper, or non-consumed module.  A module may be",
            "called non-consumed only after checking `in_main_closure` and its reverse imports.",
            "",
            "## Files",
            "",
            "- `RH-SHORT-MODULE-MANIFEST.json`: complete machine-readable manifest.",
            "- `computations/build_rh_short_module_manifest.py`: reproducible generator.",
            "- `computations/check_rh_short_module_manifest.py`: coverage checker.",
        ]
    )
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(
        f"PASS: {len(records)} modules, {payload['line_count']} lines, "
        f"{len(closure)} modules in final import closure"
    )


if __name__ == "__main__":
    main()

