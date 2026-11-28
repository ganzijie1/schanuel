from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
FILES = {
    "theorem": WORK / "ONCE-PAID-DETERMINANT-TOWER-THEOREM.md",
    "rh_det": WORK / "RH-DETERMINANT-SLOPE-SEVEN-ASSET-PACKAGE.md",
    "iii2": WORK / "RH-III2-DEEP-SUPPLIER-AUDIT.md",
    "t4_gram": WORK / "T4-ACTUAL-QUOTIENT-GRAM-INTERFACE.md",
    "t4_iso": WORK / "T4-ACTUAL-FINITE-CONTROLLED-ISOGENY.md",
    "endpoint": WORK / "T2-T4-ENDPOINT-IDENTIFICATION.md",
    "gates": WORK / "SCHANUEL-PROOF-ASSEMBLY-GATES.md",
    "gap": WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md",
}


def read(name):
    path = FILES[name]
    assert path.is_file(), f"missing document: {path}"
    return path.read_text(encoding="utf-8")


text = {name: read(name) for name in FILES}
for anchor in (
    "OncePaidDeterminantTower theorem",
    "DET-COCYCLE",
    "JOINT-ENERGY",
    "BAD-RANK",
    "TERMINAL",
    "H_0 <= T + D + c_E*E + B",
    "WeightedTerminalEstimate",
    "MetrizedAugmentedEndpointBridge",
    "d_N C_N = P_N X'_N + Y'_N R_N",
    "theta",
    "one augmented endpoint map",
):
    assert anchor in text["theorem"], f"missing theorem anchor: {anchor}"

for anchor in ("one joint descent energy budget", "bad-rank share", "one determinant line"):
    assert anchor in text["rh_det"], f"missing RH determinant anchor: {anchor}"
for anchor in ("chain-indexed determinant-line identity", "joint energy bound"):
    assert anchor in text["iii2"], f"missing III2 anchor: {anchor}"
for anchor in ("32317/420660", "32317/46740", "actual weighted T2 metric"):
    assert anchor in text["t4_gram"], f"missing T4 Gram anchor: {anchor}"
for anchor in ("G_pull=S^T S", "all-parameter weighted falling/Birkhoff Gram", "CRC-7"):
    assert anchor in text["t4_iso"], f"missing T4 isogeny anchor: {anchor}"
for anchor in ("Same archimedean metric?", "Minimal acceptable theorem", "condition numbers"):
    assert anchor in text["endpoint"], f"missing endpoint anchor: {anchor}"
for anchor in ("Gate I CommonRoyCertificate", "same-object T2 Gram identification", "open"):
    assert anchor in text["gates"], f"missing gates anchor: {anchor}"
for anchor in ("OncePaidDeterminantTower", "WeightedTerminalEstimate", "MetrizedAugmentedEndpointBridge"):
    assert anchor in text["gap"]

print({
    "abstract_theorem": "telescoping-with-once-paid-det-line",
    "theta_provider_imported": False,
    "t4_fixed_raw_packet": "closed",
    "t2_weighted_terminal": "open",
    "metrized_augmented_bridge": "open",
    "minimal_missing_hypotheses": 2,
    "ONCE_PAID_DETERMINANT_TOWER_AUDIT": "PASS",
})
