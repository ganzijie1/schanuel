from __future__ import annotations

import json
from collections import Counter, defaultdict, deque
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "RH-SHORT-MODULE-MANIFEST.json"
OUT_JSON = ROOT / "RH-SHORT-LIB-SUPPLIER-MAP.json"
OUT_MD = ROOT / "RH-SHORT-LIB-SUPPLIER-MAP.md"


def new_zone(module: str) -> str | None:
    if not module.startswith("New."):
        return None
    parts = module.split(".")
    return f"New/{parts[1]}" if len(parts) > 1 else "New"


def lib_domain(module: str) -> str:
    parts = module.split(".")
    return parts[1] if len(parts) > 1 else "Lib"


def main() -> None:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    records = {record["module"]: record for record in data["records"]}
    imports = {
        module: list(record["local_imports"]) for module, record in records.items()
    }
    reverse: dict[str, list[str]] = defaultdict(list)
    for consumer, suppliers in imports.items():
        for supplier in suppliers:
            reverse[supplier].append(consumer)

    lib_modules = sorted(module for module in records if module.startswith("Lib."))
    output_records: list[dict[str, object]] = []
    for lib in lib_modules:
        direct_new = sorted(
            consumer for consumer in reverse[lib] if consumer.startswith("New.")
        )
        downstream_zones: set[str] = set()
        seen = {lib}
        queue = deque(reverse[lib])
        while queue:
            consumer = queue.popleft()
            if consumer in seen:
                continue
            seen.add(consumer)
            zone = new_zone(consumer)
            if zone:
                downstream_zones.add(zone)
            queue.extend(reverse[consumer])
        output_records.append(
            {
                "module": lib,
                "domain": lib_domain(lib),
                "path": records[lib]["path"],
                "title": records[lib]["title"],
                "lines": records[lib]["lines"],
                "direct_new_consumers": direct_new,
                "direct_new_consumer_count": len(direct_new),
                "downstream_new_zones": sorted(downstream_zones),
            }
        )

    domain_counts = Counter(record["domain"] for record in output_records)
    domain_lines = Counter()
    domain_direct = Counter()
    for record in output_records:
        domain_lines[record["domain"]] += record["lines"]
        domain_direct[record["domain"]] += bool(record["direct_new_consumers"])

    payload = {
        "lib_module_count": len(output_records),
        "domain_counts": dict(sorted(domain_counts.items())),
        "domain_lines": dict(sorted(domain_lines.items())),
        "domain_modules_directly_imported_by_new": dict(sorted(domain_direct.items())),
        "records": output_records,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=True), encoding="utf-8")

    lines = [
        "# RH short proof: Lib supplier map",
        "",
        "This report maps every local `Lib` module to its direct `New` consumers",
        "and all downstream `New` zones.  Direct import is not a measure of",
        "mathematical importance; transitive suppliers remain load-bearing.",
        "",
        "| domain | modules | physical lines | directly imported by New |",
        "|---|---:|---:|---:|",
    ]
    for domain in sorted(domain_counts):
        lines.append(
            f"| `Lib/{domain}` | {domain_counts[domain]} | {domain_lines[domain]} | "
            f"{domain_direct[domain]} |"
        )
    lines.extend(
        [
            "",
            "The JSON companion contains one record for each of the 495 modules.",
            "A semantic audit must classify every domain and may use the direct and",
            "downstream consumer fields to locate the exact proof interfaces.",
        ]
    )
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"PASS: mapped {len(output_records)} Lib suppliers across {len(domain_counts)} domains")


if __name__ == "__main__":
    main()

