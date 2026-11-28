from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "RH-SHORT-LIB-SUPPLIER-MAP.json"


def main() -> None:
    data = json.loads(MAP.read_text(encoding="utf-8"))
    records = data["records"]
    assert len(records) == data["lib_module_count"] == 495
    assert len({record["module"] for record in records}) == 495
    assert sum(data["domain_counts"].values()) == 495
    assert len(data["domain_counts"]) == 18
    expected = {
        "Adelic", "Analytic", "ClassField", "CM", "Cohomology", "Cyclotomic",
        "DiscreteSeries", "GaloisRep", "General", "GLn", "LocalGL",
        "PadicComparison", "PadicHodge", "Shimura", "SiegelWeil", "Weil",
        "Base", "Speed",
    }
    assert set(data["domain_counts"]) == expected
    for record in records:
        assert record["downstream_new_zones"], f"no New consumer path: {record['module']}"
    print("PASS: all 495 Lib modules mapped to downstream New proof zones")


if __name__ == "__main__":
    main()
