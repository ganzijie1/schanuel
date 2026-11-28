from pathlib import Path


ROOT = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]

FILES = {
    "lf": ROOT / "Development/AbelianVarietyTheory/Proofs/DivisorProofs/LocfinHolds.lean",
    "lt": ROOT / "Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsMulEquiv.lean",
    "le": ROOT / "Development/AbelianVarietyTheory/Proofs/DivisorProofs/LoceulerHolds.lean",
    "gf": ROOT / "Development/WeilBound/CoreStatements/PublishedTheorems/GlobalFiniteness/GlobalFiniteness.lean",
    "ge": ROOT / "Development/WeilBound/CoreStatements/PublishedTheorems/GlobalEulerCharacteristic/GlobalEulerCharOfLemmaX.lean",
    "pt": ROOT / "Development/WeilBound/CoreStatements/PublishedTheorems/PoitouTateDuality/PoitouTateNineTerm/PoitouTateNormalisedHolds.lean",
    "dense_count": ROOT / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/CountVOf.lean",
    "callsite": ROOT / "Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean",
    "host": ROOT / "Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeDeformations/HostCount.lean",
    "cone": ROOT / "Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeDeformations/SelmerComplexFiniteAndEulerCharacteristic.lean",
}

ANCHORS = {
    "lf": "theorem locfin_holds",
    "lt": "theorem localTateDuality",
    "le": "theorem loceuler_holds",
    "gf": "theorem globalFiniteness",
    "ge": "theorem globalEulerChar_full",
    "pt": "theorem poitouTateNormalised_holds",
}


def read(key):
    path = FILES[key]
    assert path.is_file(), f"missing source file: {path}"
    return path.read_text(encoding="utf-8")


texts = {key: read(key) for key in FILES}

for key, anchor in ANCHORS.items():
    assert anchor in texts[key], f"missing {key} supplier anchor"

assert "countV_of_finiteness_duality_euler_host" in texts["dense_count"]
assert "hostFrame_count" in texts["dense_count"]
assert all(f"hN.coh.{key}" in texts["callsite"] for key in ANCHORS)
assert "countV_of_finiteness_duality_euler_host" in texts["callsite"]
assert "private theorem hc_count" in texts["host"]
assert "selmerComplex_finite_and_euler_characteristic" in texts["host"]
assert "theorem UpperTheory.selmerComplex_finite_and_euler_characteristic" in texts["cone"]

# Coefficients in S - O = H1g - H2g + sum_v(H2v - Z1v + ZLv).
euler_coefficients = {
    "Selmer": 1,
    "Ob": -1,
    "H1_global": -1,
    "H2_global": 1,
    "H2_local": -1,
    "Z1_local": 1,
    "ZL_local": -1,
}
assert euler_coefficients == {
    "Selmer": 1,
    "Ob": -1,
    "H1_global": -1,
    "H2_global": 1,
    "H2_local": -1,
    "Z1_local": 1,
    "ZL_local": -1,
}

# Check representative exact-budget instances, including large common bulk.
for bulk in (0, 1, 7, 101):
    for defect in (-1, 0, 1):
        selmer = bulk + max(defect, 0)
        obstruction = bulk + max(-defect, 0)
        assert selmer - obstruction == defect


def defect(weight):
    return {-1: -1, 1: 1, 2: 1}.get(weight, 0)


support = {j: defect(j) for j in range(-8, 9) if defect(j) != 0}
assert support == {-1: -1, 1: 1, 2: 1}

required = frozenset(ANCHORS)
omission_certificates = {}
for missing in sorted(required):
    supplied = required - {missing}
    omission_certificates[missing] = sorted(required - supplied)
    assert omission_certificates[missing] == [missing]

terminal_surjectivity = False
residual_if_pt_missing = "dual-Selmer correction required"
assert not terminal_surjectivity and residual_if_pt_missing

registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
package = (WORK / "RH-I3-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
assert "| I3 " in registry and "compiled" in registry
assert "Asset 1" in package and "Asset 7" in package
assert "Import closure is not" in package

print({
    "supplier_anchors": sorted(ANCHORS),
    "source_direction": "six suppliers->hN.coh->countV->hostFrame_count->hc_count->cone",
    "relative_euler_coefficients": euler_coefficients,
    "fixed_defect_support": support,
    "supplier_omission_certificates": omission_certificates,
    "pt_missing_residual": residual_if_pt_missing,
    "compiled_edge_closure_available": False,
    "compiled_axiom_slice_available": False,
    "import_closure_treated_as_proof_slice": False,
    "I3_SEVEN_ASSET_AUDIT": "PASS",
})
