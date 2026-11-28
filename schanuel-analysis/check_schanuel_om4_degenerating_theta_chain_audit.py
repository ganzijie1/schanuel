#!/usr/bin/env python3
"""Contract checker for the OM-4 degenerating theta-chain audit."""

from __future__ import annotations

import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPORT = HERE / "SCHANUEL-OM4-DEGENERATING-THETA-CHAIN-AUDIT.md"
BRIDGE = HERE / "SCHANUEL-ONE-MOTIVE-THETA-BRIDGE-AUDIT.md"
AMPLIFIER = HERE / "SCHANUEL-MULTILEVEL-THETA-MULTIPLICITY-AMPLIFIER.md"


def require(text: str, phrase: str) -> None:
    if phrase not in text:
        raise AssertionError(f"missing required phrase: {phrase}")


def main() -> None:
    report = REPORT.read_text(encoding="utf-8")
    bridge = BRIDGE.read_text(encoding="utf-8")
    amplifier = AMPLIFIER.read_text(encoding="utf-8")

    # The report must retain the exact source object and both upstream contracts.
    for phrase in (
        "M_t = [u : Z -> G_m^s]",
        "u(1) = (a_1,...,a_s)",
        "rank Y = 1",
        "rank X = s",
        "injective with finite cokernel",
        "false for `s>1`",
        "For `s=1`",
        "A minimal polarization envelope is constructible",
        "X = Y = Z^s",
        "q^(B(x,y)) c(x,y)",
        "It is not an identification with `M_t`",
        "Riemann theta is not the RH theta lift",
        "PolarizedEnvelopeToAutomorphicThetaChain",
        "This audit constructs neither arrow by analogy",
        "does not prove Schanuel's conjecture",
    ):
        require(report, phrase)

    for stage in range(1, 8):
        require(report, f"OM4-{stage}")
    for test in range(1, 10):
        require(report, f"G{test}")

    # Every non-geometric amplifier obligation must remain explicitly open.
    open_rows = (
        "recover exact `M_t` endpoint and labels | **open**",
        "one automorphic theta-lift stage | **open; first repaired failure**",
        "`m` compatible labelled stages | **open**",
        "stagewise nonvanishing | **open**",
        "finite-divisor jet gain | **open**",
        "common seesaw/Rallis return | **open**",
        "positive net gain after boundary loss | **open**",
    )
    for row in open_rows:
        require(report, row)

    # The direct and repaired invalid arrows must both be visible.
    if report.count("-/->") < 2:
        raise AssertionError("both invalid arrows are not recorded")
    require(report, "M_t  -/->  pointwise polarizable boundary log 1-motive")
    require(report, "degenerating Riemann theta section")
    require(report, "labelled automorphic theta-lift stage L_j")

    # It must explicitly consume the relevant fields of the local contracts.
    for phrase in ("OM-4 Degenerating theta chain", "construct m labelled theta stages"):
        require(bridge, phrase)
    for phrase in ("TMA-2 Chain", "TMA-4 Nonvanishing", "TMA-5 Arithmetic gain",
                   "TMA-7 Return identity"):
        require(amplifier, phrase)

    # Primary-source anchors supporting rank/polarization, limits, and asymptotics.
    urls = re.findall(r"<([^>]+)>", report)
    required_domains = ("cambridge.org", "arxiv.org/abs/alg-geom/9608014",
                        "arxiv.org/abs/2101.04024", "link.springer.com")
    for domain in required_domains:
        if not any(domain in url for url in urls):
            raise AssertionError(f"missing primary-source anchor containing {domain}")

    # Guard against common overclaims.
    forbidden = (
        "OM-4 is proved",
        "OM-4 is complete",
        "therefore Schanuel",
        "proves Schanuel's conjecture",
        "each Riemann theta coefficient is a theta lift",
    )
    for phrase in forbidden:
        if phrase in report:
            raise AssertionError(f"forbidden overclaim: {phrase}")

    if len(report.splitlines()) < 250:
        raise AssertionError("audit unexpectedly short")

    print("PASS: OM-4 audit records the rank obstruction, conditional envelope, and first repaired failure")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise
