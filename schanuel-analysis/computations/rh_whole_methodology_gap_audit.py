#!/usr/bin/env python3
"""Low-memory schema audit for the whole-proof RH methodology gap matrix.

This checks documentation coverage only.  It is not a proof checker and makes
no RH, GRH, or Schanuel completion claim.
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md"

DIMENSIONS = ("AM", "AS", "LG", "QH", "FL", "FM", "TR", "TB")
LAYERS = (
    "A_ANALYTIC",
    "F_FINITE_HARMONIC",
    "C_COHOMOLOGY",
    "G_GALOIS",
    "U_AUTOMORPHIC",
    "R_TRACE",
    "Y_GEOMETRY",
    "D_DETERMINANT",
    "L_LEAN",
    "E_END_TO_END",
)
STATES = {"closed", "partial", "open"}


def marked_lines(text: str, begin: str, end: str) -> list[str]:
    body = text.split(begin, 1)[1].split(end, 1)[0]
    return [line for line in body.splitlines() if line.startswith("|")]


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def main() -> None:
    text = DOC.read_text(encoding="utf-8")
    errors: list[str] = []

    matrix = [cells(line) for line in marked_lines(text, "<!-- GAP-MATRIX-BEGIN -->", "<!-- GAP-MATRIX-END -->")]
    header = matrix[0]
    expected_header = ["layer_id", "证明层", *DIMENSIONS]
    if header != expected_header:
        errors.append(f"matrix header mismatch: {header!r}")

    rows = [row for row in matrix[2:] if row and row[0] in LAYERS]
    found_layers = tuple(row[0] for row in rows)
    if found_layers != LAYERS:
        errors.append(f"layer order/coverage mismatch: {found_layers!r}")

    status_counts = {state: 0 for state in sorted(STATES)}
    for row in rows:
        if len(row) != 2 + len(DIMENSIONS):
            errors.append(f"{row[0]}: expected 10 cells, got {len(row)}")
            continue
        for dimension, state in zip(DIMENSIONS, row[2:]):
            if state not in STATES:
                errors.append(f"{row[0]}/{dimension}: invalid state {state!r}")
            else:
                status_counts[state] += 1

    contracts = [cells(line) for line in marked_lines(text, "<!-- GAP-CONTRACT-BEGIN -->", "<!-- GAP-CONTRACT-END -->")]
    contract_rows = [row for row in contracts[2:] if row and row[0] in LAYERS]
    contract_layers = tuple(row[0] for row in contract_rows)
    if contract_layers != LAYERS:
        errors.append(f"contract order/coverage mismatch: {contract_layers!r}")
    for row in contract_rows:
        if len(row) != 4:
            errors.append(f"{row[0]} contract: expected 4 cells, got {len(row)}")
        elif any(len(cell) < 12 for cell in row[1:]):
            errors.append(f"{row[0]} contract: evidence/gap/exit text is too short")

    required_phrases = (
        "不是最终定理清单",
        "分析机制",
        "代数/几何结构",
        "局部到整体",
        "定量高度",
        "形式化/Lean 组织",
        "失败模式",
        "可迁移性",
        "迁移边界",
        "不提供任何猜想完成宣称",
    )
    for phrase in required_phrases:
        if phrase not in text:
            errors.append(f"missing scope anchor: {phrase!r}")

    if errors:
        raise SystemExit("whole-methodology gap audit failed:\n- " + "\n- ".join(errors))

    print(f"layers={len(rows)}/{len(LAYERS)}")
    print(f"dimensions={len(DIMENSIONS)}")
    print(f"cells={sum(status_counts.values())}/{len(LAYERS) * len(DIMENSIONS)}")
    print("statuses=" + ", ".join(f"{key}:{value}" for key, value in status_counts.items()))
    print(f"gap_contracts={len(contract_rows)}/{len(LAYERS)}")
    print("schema=PASS")
    print("completion_claim=NONE")


if __name__ == "__main__":
    main()
