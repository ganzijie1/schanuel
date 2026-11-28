from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "RH-SHORT-MODULE-MANIFEST.json"


def main() -> None:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    records = data["records"]
    assert data["module_count"] == len(records)
    assert len({record["module"] for record in records}) == len(records)
    assert sum(record["lines"] for record in records) == data["line_count"]
    assert sum(data["zone_counts"].values()) == len(records)
    assert data["zone_counts"]["New/Derivatives"] == 23
    assert data["zone_counts"]["New/UpperBound"] == 55
    assert data["zone_counts"]["New/Spanning"] == 91
    assert data["zone_counts"]["New/Determinant"] == 33
    assert data["zone_counts"]["New/OneLift"] == 24
    assert data["zone_counts"]["New/Congruences"] == 53
    assert data["zone_counts"]["New/Reduction"] == 17
    assert "Main" in data["roots"] and "Statements" in data["roots"]
    for record in records:
        assert (ROOT.parent / "sources" / "grh-lean-short" / "grh-lean-main" / "grh" / record["path"]).is_file()
    print(
        f"PASS: manifest covers {len(records)} unique modules and "
        f"{data['line_count']} source lines"
    )


if __name__ == "__main__":
    main()

