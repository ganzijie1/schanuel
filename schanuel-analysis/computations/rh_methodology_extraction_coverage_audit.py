#!/usr/bin/env python3
"""Structural coverage audit for full RH methodology extraction.

This checker does not validate mathematical claims.  It ensures that the
branch inventory, discovery-path ledger, and cross-cutting toolbox cover the
same methodology packages and retain the fields needed to distinguish an
idea, paradigm, framework, and executable tool.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_GLOB = "RH-*-SEVEN-ASSET-PACKAGE.md"
INVENTORY = ROOT / "RH-METHODOLOGY-FULL-INVENTORY.md"
DISCOVERY = ROOT / "RH-METHODOLOGY-DISCOVERY-PATHS.md"
TOOLBOX = ROOT / "RH-TRANSFERABLE-METHODOLOGY-TOOLBOX.md"

INVENTORY_FIELDS = (
    "证明角色",
    "承重机制",
    "发现路径",
    "依赖与正规化",
    "预算流",
    "可迁移抽象",
    "RH 特有边界",
    "验证状态",
)

DISCOVERY_FIELDS = (
    "初始障碍",
    "旧路线为何不足",
    "结构线索",
    "候选到定理的证伪过程",
    "最终沉淀",
    "证据缺口",
)

TOOLBOX_CATEGORIES = ("新思路", "新范式", "新框架", "新工具")
TOOLBOX_FIELDS = (
    "原 RH 环节",
    "抽象模板",
    "适用条件",
    "失败模式",
    "Schanuel 可测试预测",
    "证据状态",
)


def require_file(path: Path, failures: list[str]) -> str:
    if not path.is_file():
        failures.append(f"missing_file:{path.name}")
        return ""
    return path.read_text(encoding="utf-8")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")

    packages = sorted(ROOT.glob(PACKAGE_GLOB))
    failures: list[str] = []
    inventory = require_file(INVENTORY, failures)
    discovery = require_file(DISCOVERY, failures)
    toolbox = require_file(TOOLBOX, failures)

    for package in packages:
        for label, text in (("inventory", inventory), ("discovery", discovery)):
            if package.name not in text:
                failures.append(f"{label}:missing_branch:{package.name}")

    for field in INVENTORY_FIELDS:
        if field not in inventory:
            failures.append(f"inventory:missing_field:{field}")
    for field in DISCOVERY_FIELDS:
        if field not in discovery:
            failures.append(f"discovery:missing_field:{field}")

    for category in TOOLBOX_CATEGORIES:
        if not re.search(rf"^#{{1,3}}\s+.*{re.escape(category)}", toolbox, re.M):
            failures.append(f"toolbox:missing_category:{category}")
    for field in TOOLBOX_FIELDS:
        if field not in toolbox:
            failures.append(f"toolbox:missing_field:{field}")

    print(f"packages={len(packages)}")
    print(f"inventory_branch_mentions={sum(p.name in inventory for p in packages)}")
    print(f"discovery_branch_mentions={sum(p.name in discovery for p in packages)}")
    print("mathematical_completion_claim=NONE")
    if failures:
        for failure in failures:
            print(f"FAIL:{failure}")
        raise SystemExit(1)
    print("METHODOLOGY_EXTRACTION_STRUCTURE=PASS")


if __name__ == "__main__":
    main()
