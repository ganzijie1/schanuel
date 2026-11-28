"""Low-memory checker for A3 GlobalChargeOwnerAudit."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "computations" / "rh_global_charge_owner_audit_a3.json"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["audit_id"] == "A3_GLOBAL_CHARGE_OWNER_AUDIT"
    assert data["policy"]["name_only_merge_forbidden"] is True
    assert data["policy"]["exact_identity_cost"] == 0

    for relative, expected in data["evidence_files"].items():
        path = ROOT / relative
        assert path.is_file(), relative
        assert sha256(path) == expected, f"evidence hash changed: {relative}"

    a4 = json.loads((ROOT / data["activity_spine"]["artifact"]).read_text(encoding="utf-8"))
    assert a4["audit_id"] == data["activity_spine"]["audit_id"]
    assert a4["artifact"]["source_commit"] == data["activity_spine"]["source_commit"]
    declarations = {node["declaration"] for node in a4["nodes"]}
    assert "CountI/CountII/CountIII/CountV/CountZ suppliers" in declarations
    assert "UpperTheory.V.HV.sumOut" in declarations
    assert "UpperTheory.V.HV.vwin_of_counts" in declarations

    rows = data["charges"]
    ids = [row["charge_id"] for row in rows]
    assert len(ids) == len(set(ids))
    required_categories = {
        "Landau tail",
        "Fourier factor-two",
        "Selmer defect",
        "aux prime",
        "theta/bad place",
        "trace/frame energy",
        "finite index/Gram",
        "cover energy",
    }
    assert {row["category"] for row in rows} == required_categories

    required_columns = {
        "charge_id", "category", "provider", "owner", "consumer",
        "object_certificate", "activity", "cost_type", "exact_identity",
        "cost", "duplicate", "orphan", "terminal_omission", "status", "evidence",
    }
    for row in rows:
        assert required_columns <= row.keys(), row["charge_id"]
        assert row["provider"] and row["owner"] and row["consumer"]
        if row["exact_identity"]:
            assert row["cost"] == 0
            assert row["cost_type"] == "EXACT"
        if row["activity"].startswith("OPEN_NO_A4"):
            assert row["orphan"] is True and row["status"] == "OPEN"
        if "missing" in row["object_certificate"].lower() or "not joined" in row["object_certificate"].lower():
            assert row["status"].startswith("OPEN") or row["status"] == "ZERO_COST_LOCAL"

    summary = {
        "charge_rows": len(rows),
        "exact_zero_cost_rows": sum(row["exact_identity"] for row in rows),
        "verified_local_active_rows": sum(row["status"] == "VERIFIED_LOCAL_ACTIVE" for row in rows),
        "open_rows": sum(row["status"].startswith("OPEN") for row in rows),
        "orphan_rows": sum(row["orphan"] for row in rows),
        "terminal_omission_rows": sum(row["terminal_omission"] for row in rows),
        "proven_duplicate_rows": sum(row["duplicate"] for row in rows),
        "duplicate_candidates_prevented": sum(
            issue["kind"] == "duplicate_candidate" and issue["status"] == "PREVENTED"
            for issue in data["issues"]
        ),
    }
    for key, value in summary.items():
        assert data["result"][key] == value, (key, value, data["result"][key])
    assert data["result"]["global_charge_ownership"] == "OPEN"
    assert data["result"]["completion_claim"] is False

    # Anchor checks prevent a ledger row from surviving after its evidence text changes.
    anchors = {
        "RH-I1-SEVEN-ASSET-PACKAGE.md": ["growth is charged to the two tails", "must not be silently removed or charged again downstream"],
        "RH-I2-SEVEN-ASSET-PACKAGE.md": ["Five appearances must remain separate", "Their numerical equality gives no permission"],
        "RH-I3-SEVEN-ASSET-PACKAGE.md": ["relative Euler budget -> fixed defect -> relation budget -> CountV", "This is a relative defect"],
        "RH-I4-SEVEN-ASSET-PACKAGE.md": ["The older `HV.countI : CorG -> CountI` is a separate generic route", "log r1 + log r2"],
        "RH-THETA-BASECHANGE-INDUCTION-SEVEN-ASSET-PACKAGE.md": ["bad places 加入 ramification/provider exceptional places", "最终 `SplitBad`/unramified consumer"],
        "RH-II4-SEVEN-ASSET-PACKAGE.md": ["Main, loop, density and energy have", "Unique charge sites are"],
        "RH-DETERMINANT-SLOPE-SEVEN-ASSET-PACKAGE.md": ["finite relative index", "infinite Gram loss", "cover descent"],
        "RH-III2-GEOMETRY-COVOLUME-SEVEN-ASSET-PACKAGE.md": ["ChainCompositionCertificate", "actual L3 consumer binding"],
    }
    for relative, needles in anchors.items():
        text = (ROOT / relative).read_text(encoding="utf-8")
        for needle in needles:
            assert needle in text, f"missing anchor {relative}: {needle}"

    summary["A3_GLOBAL_CHARGE_OWNER_AUDIT"] = "PASS"
    summary["completion_claim"] = False
    print(summary)


if __name__ == "__main__":
    main()
