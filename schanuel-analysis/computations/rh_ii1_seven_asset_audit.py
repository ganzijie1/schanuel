from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
FILES = {
    "span": SRC / "Formalism/LocalToGlobal/GroupLattices/ServJointF.lean",
    "inputs": SRC / "Formalism/LocalToGlobal/Divisibility/Inputs.lean",
    "clauses": SRC / "Formalism/LocalToGlobal/Divisibility/ConstantGeTwentyEight.lean",
    "shift": SRC / "Formalism/QuotientMetricDivisors/HermitianTwistDivisors/TwistedLatticeNaturality.lean",
    "dual": SRC / "Formalism/QuotientMetricDivisors/HermitianTwistDivisors/DivIntoDual.lean",
    "bridge": SRC / "Formalism/LocalToGlobal/Divisibility/RecBridge.lean",
}


def read(name):
    path = FILES[name]
    assert path.is_file(), f"missing source: {path}"
    return path.read_text(encoding="utf-8")


text = {name: read(name) for name in FILES}

for anchor in ("theorem perToVal2F", "Submodule.span_induction", "theorem val2AllAtRF", "LocalQuadraticParts.adm2", "Dc.Pt", "Nu"):
    assert anchor in text["span"]
for anchor in ("def shiftZ", "⌊sg w⌋", "def shiftLat"):
    assert anchor in text["inputs"]
for anchor in ("structure DivInputsR", "def DivClausesR", "theorem divClausesR_of", "Int.floor_le_ceil", "28", "Q"):
    assert anchor in text["clauses"]
for anchor in ("theorem shift_slope_mu", "theorem shift_existence", "theorem divisor_into_dual_shift"):
    assert anchor in text["shift"]
for anchor in ("theorem divisor_into_dual_lattice", "mem_range_of_vw_nonneg"):
    assert anchor in text["dual"]
for anchor in ("theorem wordFacts_of_face", "theorem DivisionPackage.wordFacts", "val2AllAtRF", "theorem linkDIVt_of_rows"):
    assert anchor in text["bridge"]

package = (WORK / "RH-II1-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
gap = (WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md").read_text(encoding="utf-8")
for heading in ("active causal graph", "object and normalization graph", "floor, slope and numerical budget", "reusable interfaces", "failure certificates", "applicability and tower boundary", "low-memory audit"):
    assert heading in package
for anchor in ("adm2", "val2AllAtRF", "divClausesR_of", "wordFacts", "linkDIVt", "annColength", "zero-pairing", "outer"):
    assert anchor in package
assert "II1 迭代 theta lift 强整除" in registry
assert "II1" in gap and "outer-tower" in gap

print({
    "fixed_source_files": len(FILES),
    "active_route": "adm2->val2AllAtRF->divClausesR_of->wordFacts->linkDIVt",
    "provider_types": ["VALUATION", "EXACT-LOCAL-GLOBAL", "ARCH-NORM", "NUMERIC-ABSORPTION"],
    "theta_supplier_recounted": False,
    "compiled_closure": False,
    "outer_tower_closure": False,
    "II1_SEVEN_ASSET_AUDIT": "PASS",
})
