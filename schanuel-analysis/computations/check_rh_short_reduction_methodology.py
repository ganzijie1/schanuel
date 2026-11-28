from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "RH-SHORT-REDUCTION-METHODOLOGY.md"
MANIFEST = ROOT / "RH-SHORT-MODULE-MANIFEST.json"


def main() -> None:
    text = DOC.read_text(encoding="utf-8")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    modules = [
        record["module"]
        for record in manifest["records"]
        if record["zone"] == "New/Reduction"
    ]
    assert len(modules) == 17
    for module in modules:
        short = module.removeprefix("New.Reduction.").replace(".", "/")
        assert f"`{short}`" in text, f"unclassified reduction module: {module}"
    required = [
        "Twist-per-prime, one-owner principle",
        "Short-and-enough separation",
        "Main-term cancellation as design criterion",
        "SR-AT1",
        "SR-AT8",
        "Schanuel remains open",
        "m * totalRemainder <= f * a * log(b)^5",
    ]
    for item in required:
        assert item in text, f"missing reduction contract item: {item}"
    print("PASS: all 17 Reduction modules classified and migration contract present")


if __name__ == "__main__":
    main()

