#!/usr/bin/env python3
"""Reproducibility and contract checker for the Rubinstein V2 transfer audit."""

from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPORT = HERE / "RUBINSTEIN-RH-V2-THETA-MULTIPLICITY-TRANSFER-AUDIT.md"
PDF = HERE.parent / "sources" / "rubinstein-rh" / "zeta-paper-v2-2026-11-22.pdf"
EXPECTED_SHA256 = "B49DE5037AF55C6DF66843DB710332A358C4EB1D2799581C673CD2EA17E8EA40"


def require(text: str, phrase: str) -> None:
    if phrase not in text:
        raise AssertionError(f"missing required phrase: {phrase}")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest().upper()


def pdf_pages(path: Path) -> int:
    result = subprocess.run(
        ["pdfinfo", str(path)],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    match = re.search(r"^Pages:\s+(\d+)\s*$", result.stdout, re.MULTILINE)
    if not match:
        raise AssertionError("pdfinfo did not report a page count")
    return int(match.group(1))


def main() -> None:
    if not PDF.is_file():
        raise AssertionError(f"missing pinned source PDF: {PDF}")
    if sha256(PDF) != EXPECTED_SHA256:
        raise AssertionError("source PDF hash does not match official Version 2 audit pin")
    if pdf_pages(PDF) != 265:
        raise AssertionError("expected the 265-page Version 2 PDF")

    report = REPORT.read_text(encoding="utf-8")
    compact = re.sub(r"\s+", " ", report)
    for phrase in (
        "standalone proof of RH",
        "proves none of those thirteen hypotheses outright",
        "simulated multiplicity",
        "It is not literal geometric multiplicity",
        "(B: actual integrality/compatibility, quoted)",
        "Theorem G / `VWinAt`",
        "`H0--H11 => (M)`",
        "H12 | uniform supply on arbitrarily large windows | assumed",
        "T-S1 Same owner",
        "T-S8 Supply",
        "The first serious bottleneck is not optimizing the number of theta levels",
        "No claim of a proof of RH or Schanuel's conjecture is made here",
    ):
        require(compact, phrase)

    for section in range(13):
        require(report, f"## {section}.")

    for hypothesis in range(13):
        require(report, f"H{hypothesis}")

    forbidden = (
        "RH is proved unconditionally",
        "Schanuel's conjecture is proved",
        "the Lean development proves every hypothesis",
        "simulated multiplicity is geometric multiplicity",
    )
    for phrase in forbidden:
        if phrase in report:
            raise AssertionError(f"forbidden overclaim: {phrase}")

    if len(report.splitlines()) < 300:
        raise AssertionError("audit unexpectedly short")

    print("PASS: pinned 265-page V2 source and conditional theta-transfer ledger verified")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise
