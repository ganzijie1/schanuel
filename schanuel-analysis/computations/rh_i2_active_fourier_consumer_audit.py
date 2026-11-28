"""Independent fixed-file checker for the I2 active finite-Fourier audit."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path


ANALYSIS = Path(__file__).resolve().parents[1]
WORKSPACE = ANALYSIS.parent
SOURCE_ROOT = WORKSPACE / "anthropic-rh-grh" / "lean-source"
AUDIT = Path(__file__).with_suffix(".json")
A4 = ANALYSIS / "rh-active-consumer-slice-a4.json"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_source(relative: str) -> str:
    return (SOURCE_ROOT / relative).read_text(encoding="utf-8")


def assert_order(text: str, anchors: list[str]) -> None:
    positions = [text.index(anchor) for anchor in anchors]
    assert positions == sorted(positions), list(zip(anchors, positions))


def main() -> None:
    data = json.loads(AUDIT.read_text(encoding="utf-8"))
    assert data["scope"]["fixed_files_only"] is True
    assert data["scope"]["full_tree_scan"] is False
    assert data["scope"]["mathematical_completion_claim"] is False

    head = subprocess.check_output(
        ["git", "-C", str(SOURCE_ROOT), "rev-parse", "HEAD"], text=True
    ).strip()
    assert head == data["artifact"]["source_commit"]
    assert digest(A4) == data["artifact"]["a4_sha256"]

    source_text: dict[str, str] = {}
    for row in data["source_files"]:
        path = SOURCE_ROOT / row["path"]
        assert digest(path) == row["sha256"], row["path"]
        source_text[row["path"]] = path.read_text(encoding="utf-8")
        status = subprocess.check_output(
            ["git", "-C", str(SOURCE_ROOT), "status", "--short", "--", row["path"]],
            text=True,
        ).strip()
        assert not status, (row["path"], status)

    balance = source_text[
        "src/Development/AutomorphicArithmetic/DedekindLFunctions/"
        "LandauTheorems/ChBalance.lean"
    ]
    core = source_text[
        "src/Development/AutomorphicArithmetic/DedekindLFunctions/"
        "LandauTheorems/ChCore.lean"
    ]
    top = source_text[
        "src/Development/AutomorphicArithmetic/DedekindLFunctions/"
        "LandauTheorems/ChTop.lean"
    ]
    strongly = source_text[
        "src/Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean"
    ]
    split = source_text[
        "src/Development/AutomorphicArithmetic/DedekindLFunctions/SplitInertia.lean"
    ]

    assert_order(
        balance,
        ["lemma cardI", "lemma ounram", "lemma lunram", "lemma lsplit", "lemma ld", "lemma askExp", "theorem ch_balance"],
    )
    for anchor in ["sum_cut", "inner_eq", "colour_sum", "PB.card_notPhi", "PB.sum_partner"]:
        assert anchor in balance
    assert_order(core, ["lemma core", "ch_balance D S hD", "theorem ch_core", "CharacterBalanceMoves.core"])
    for anchor in ["2 * b / x", "delta2 T2 / 2", "2 * (TT.card"]:
        assert anchor in core
    for anchor in ["theorem colour_sum", "lemma card_G", "theorem partner_bijection"]:
        assert anchor in strongly
    for anchor in ["structure HostFactsS", "def IdentU", "def ChainCoreH", "def gapA"]:
        assert anchor in split
    assert "import Development.AutomorphicArithmetic.DedekindLFunctions.SplitInertia" in top
    assert "ChBalance" not in top and "ChCore" not in top and "ch_balance" not in top
    assert_order(top, ["lemma ch_top_main_eq", "theorem ch_top"])

    charges = data["budget_charges"]
    assert len(charges) == 5
    assert len({row["id"] for row in charges}) == 5
    assert len({row["origin"] for row in charges}) == 5
    assert all(row["value"] == 2 and row["merge_allowed"] is False for row in charges)
    assert all(row["cost"] == 0 for row in data["zero_cost_exact_steps"])
    assert data["normalization"]["complement_indicator"] == "(1 - chC(g))/2"
    assert data["normalization"]["partner_multiplicity"] == 1

    a4 = json.loads(A4.read_text(encoding="utf-8"))
    assert len(a4["source_files"]) == 12
    forbidden = ("ch_balance", "ch_core", "ch_top", "ChainCoreH")
    hits: list[tuple[str, str]] = []
    for row in a4["source_files"]:
        path = SOURCE_ROOT / row["path"]
        assert digest(path) == row["sha256"], row["path"]
        text = path.read_text(encoding="utf-8")
        hits.extend((row["path"], token) for token in forbidden if token in text)
    assert not hits, hits

    assert data["active_consumer"]["local_status"] == "CLOSED"
    assert data["active_consumer"]["a4_final_consumer"] == "UNIDENTIFIED"
    assert data["compiled_status"]["final_join"] == "OPEN"
    assert data["semantic_status"]["ch_top_to_ch_core_actual_callsite"] == "OPEN"
    assert data["semantic_status"]["ch_core_to_a4_count_branch"] == "OPEN"
    assert data["axiom_status"]["status"] == "OPEN"
    assert data["result"]["overall"] == "OPEN"
    assert data["result"]["completion_claim"] is False

    print(
        json.dumps(
            {
                "fixed_source_files": len(source_text),
                "a4_pinned_files": len(a4["source_files"]),
                "a4_direct_anchor_hits": len(hits),
                "factor_two_rows": len(charges),
                "local_chain": "CLOSED",
                "final_join": "OPEN",
                "completion_claim": False,
                "RH_I2_ACTIVE_FOURIER_CONSUMER_AUDIT": "PASS"
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
