#!/usr/bin/env python3
"""Structural audit for RH methodology packages.

This checker deliberately does not certify any mathematical statement.  It
only prevents a branch summary from being counted as a methodology package
unless all seven asset classes and three evidence boundaries are present.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_GLOB = "RH-*-SEVEN-ASSET-PACKAGE.md"

ASSET_HEADINGS = {
    "causal_chain": re.compile(r"^##\s+.*(?:Asset\s+1\b|资产一)", re.I | re.M),
    "normalization": re.compile(r"^##\s+.*(?:Asset\s+2\b|资产二)", re.I | re.M),
    "budget_flow": re.compile(r"^##\s+.*(?:Asset\s+3\b|资产三)", re.I | re.M),
    "reusable_interface": re.compile(r"^##\s+.*(?:Asset\s+4\b|资产四)", re.I | re.M),
    "failure_certificate": re.compile(r"^##\s+.*(?:Asset\s+5\b|资产五)", re.I | re.M),
    "scope_boundary": re.compile(r"^##\s+.*(?:Asset\s+6\b|资产六)", re.I | re.M),
    "formal_computational_tool": re.compile(
        r"^##\s+.*(?:Asset\s+7\b|资产七)", re.I | re.M
    ),
}

EVIDENCE_BOUNDARIES = {
    "source_or_formal_anchor": re.compile(r"(?:\.lean\b|formal/|source|源码)", re.I),
    "explicit_open_boundary": re.compile(
        r"(?:\bopen\b|开放|未闭合|boundary|边界)", re.I
    ),
    "reproducible_tool": re.compile(
        r"(?:computations/|checker|audit|审计器|检查器|工具)", re.I
    ),
}


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")

    packages = sorted(ROOT.glob(PACKAGE_GLOB))
    if not packages:
        raise SystemExit("no seven-asset packages found")

    failures: list[str] = []
    for package in packages:
        text = package.read_text(encoding="utf-8")
        missing_assets = [
            name for name, pattern in ASSET_HEADINGS.items() if not pattern.search(text)
        ]
        missing_evidence = [
            name
            for name, pattern in EVIDENCE_BOUNDARIES.items()
            if not pattern.search(text)
        ]
        print(
            f"package={package.name} assets={7 - len(missing_assets)}/7 "
            f"evidence_boundaries={3 - len(missing_evidence)}/3"
        )
        for name in missing_assets:
            failures.append(f"{package.name}:missing_asset:{name}")
        for name in missing_evidence:
            failures.append(f"{package.name}:missing_evidence:{name}")

    print(f"packages={len(packages)}")
    print("mathematical_completion_claim=NONE")
    if failures:
        for failure in failures:
            print(f"FAIL:{failure}")
        raise SystemExit(1)
    print("SEVEN_ASSET_PACKAGE_STRUCTURE=PASS")


if __name__ == "__main__":
    main()
