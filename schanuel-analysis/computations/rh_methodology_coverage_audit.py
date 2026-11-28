#!/usr/bin/env python3
"""Check structural completeness of the RH methodology asset matrix.

This is deliberately a schema audit, not a proof-completion metric.  It checks
that every numbered proof branch is represented and that each row has all
seven methodology fields.  Mathematical closure still requires the evidence
described in those fields and the end-to-end integration audit.
"""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "RH-METHODOLOGY-ASSET-REGISTRY.md"

REQUIRED_NUMBERED = {
    "V1",
    "I1",
    "I2",
    "I3",
    "I4",
    "II1",
    "II2",
    "II3",
    "II4",
    "III1",
    "III2",
    "III3",
    "B",
}
STATUS_WORDS = ("closed", "partial", "open")


def matrix_lines(text: str) -> list[str]:
    start = text.index("### 2.2 七项资产覆盖矩阵")
    end = text.index("### 2.3 全证明覆盖约束", start)
    return [line for line in text[start:end].splitlines() if line.startswith("|")]


def parse_rows(lines: list[str]) -> list[list[str]]:
    rows: list[list[str]] = []
    for line in lines:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not cells or cells[0] == "RH 主干" or set(cells[0]) == {"-"}:
            continue
        rows.append(cells)
    return rows


def main() -> None:
    rows = parse_rows(matrix_lines(REGISTRY.read_text(encoding="utf-8")))
    errors: list[str] = []
    tags: set[str] = set()
    status_counts = {status: 0 for status in STATUS_WORDS}

    for row in rows:
        if len(row) != 8:
            errors.append(f"{row[0]!r}: expected branch plus seven assets, got {len(row)} cells")
            continue

        match = re.match(r"^(V1|III?[1-4]|I[1-4]|B)(?:\s|$)", row[0])
        if match:
            tags.add(match.group(1))

        for index, cell in enumerate(row[1:], start=1):
            states = [state for state in STATUS_WORDS if re.search(rf"\b{state}\b", cell)]
            if len(states) != 1:
                errors.append(
                    f"{row[0]!r}, asset {index}: expected exactly one explicit status, got {states}"
                )
            else:
                status_counts[states[0]] += 1

    missing = sorted(REQUIRED_NUMBERED - tags)
    extra = sorted(tags - REQUIRED_NUMBERED)
    if missing:
        errors.append(f"missing numbered branches: {', '.join(missing)}")
    if extra:
        errors.append(f"unexpected numbered branches: {', '.join(extra)}")

    if errors:
        raise SystemExit("RH methodology coverage audit failed:\n- " + "\n- ".join(errors))

    total_assets = sum(status_counts.values())
    print(f"rows={len(rows)}")
    print(f"numbered_branches={len(tags)}/{len(REQUIRED_NUMBERED)}")
    print(f"asset_cells={total_assets} (expected {7 * len(rows)})")
    print("statuses=" + ", ".join(f"{key}:{value}" for key, value in status_counts.items()))
    print("schema=PASS")
    print("completion_claim=NONE (evidence and end-to-end integration remain separate)")


if __name__ == "__main__":
    main()
