#!/usr/bin/env python3
"""Audit whether the RH registry contains methodology content, not just statuses.

This is intentionally separate from ``rh_methodology_coverage_audit.py``.
Coverage checks that every branch and field exists.  Depth checks whether a
field records an actual asset: a mechanism, ledger, interface, obstruction,
boundary, or reproducible tool.  An explicit ``partial``/``open`` placeholder
is allowed, but is reported as unfinished and can never support a completion
claim.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "RH-METHODOLOGY-ASSET-REGISTRY.md"
STATUS_RE = re.compile(r"^(closed|partial|open)(?:\s*[：:]\s*(.*))?$", re.DOTALL)
FIELDS = (
    "causal_chain",
    "normalization",
    "budget_flow",
    "reusable_interface",
    "failure_certificate",
    "scope_boundary",
    "formal_computational_tool",
)

# A long status note can still be only a theorem summary.  These cues require
# each asset column to name the kind of methodological content it is supposed
# to carry.  This is deliberately a reporting audit rather than a proof of
# completeness: missing cues remain visible gaps and cannot support a global
# completion claim.
ASSET_CUES = {
    "causal_chain": re.compile(
        r"(?:->|→|supplier|consumer|route|chain|pipeline|因果|路径|链|供给|承重)", re.I
    ),
    "normalization": re.compile(
        r"(?:normal|object|frame|metric|twist|place|weight|rank|对象|归一|坐标|度量|扭曲|位置|权重|秩)",
        re.I,
    ),
    "budget_flow": re.compile(
        r"(?:budget|constant|threshold|bound|defect|rank|dim|index|denominator|预算|常数|阈值|界|缺陷|秩|维数|指数|分母)",
        re.I,
    ),
    "reusable_interface": re.compile(
        r"(?:interface|contract|certificate|adapter|lemma|theorem|接口|契约|证书|适配|引理|定理)",
        re.I,
    ),
    "failure_certificate": re.compile(
        r"(?:fail|failure|obstruction|mismatch|unused|no-go|counter|失败|阻碍|不匹配|未使用|反例|不能|不可)",
        re.I,
    ),
    "scope_boundary": re.compile(
        r"(?:boundary|scope|only|requires?|unless|not |general|limit|边界|范围|仅|只对|要求|不能|不可|推广|限于)",
        re.I,
    ),
    "formal_computational_tool": re.compile(
        r"(?:\.py\b|checker|audit|scan|Lean|compiled|source|script|审计|检查器|扫描|源码|脚本|形式化|计算)",
        re.I,
    ),
}


def matrix_rows(text: str) -> list[list[str]]:
    start = text.index("### 2.2 七项资产覆盖矩阵")
    end = text.index("### 2.3 全证明覆盖约束", start)
    rows: list[list[str]] = []
    for line in text[start:end].splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if not cells or cells[0] == "RH 主干" or set(cells[0]) == {"-"}:
            continue
        rows.append(cells)
    return rows


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    rows = matrix_rows(REGISTRY.read_text(encoding="utf-8"))
    shallow: list[tuple[str, int, str]] = []
    cue_missing: list[tuple[str, int, str]] = []
    substantive = 0
    for row in rows:
        for column, cell in enumerate(row[1:], start=1):
            match = STATUS_RE.fullmatch(cell)
            if not match:
                raise SystemExit(
                    f"malformed status cell: branch={row[0]!r}, column={column}, cell={cell!r}"
                )
            detail = (match.group(2) or "").strip()
            if len(detail) < 12:
                shallow.append((row[0], column, match.group(1)))
            else:
                substantive += 1
                field = FIELDS[column - 1]
                if not ASSET_CUES[field].search(detail):
                    cue_missing.append((row[0], column, match.group(1)))

    total = 7 * len(rows)
    if substantive + len(shallow) != total:
        raise SystemExit("internal accounting mismatch")

    print(f"rows={len(rows)}")
    print(f"substantive_asset_cells={substantive}/{total}")
    strict = substantive - len(cue_missing)
    print(f"methodology_typed_cells={strict}/{total}")
    print(f"shallow_or_placeholder_cells={len(shallow)}")
    for branch, column, status in shallow:
        print(f"gap={branch} field={FIELDS[column - 1]} status={status}")
    for branch, column, status in cue_missing:
        print(
            f"untyped={branch} field={FIELDS[column - 1]} status={status} "
            "reason=no_asset_specific_cue"
        )
    print("depth_schema=PASS")
    print(
        "whole_methodology=OPEN"
        if shallow or cue_missing
        else "whole_methodology=DEPTH_COMPLETE"
    )
    print("completion_claim=NONE")


if __name__ == "__main__":
    main()
