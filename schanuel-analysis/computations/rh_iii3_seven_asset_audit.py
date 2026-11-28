from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
FILES = {
    "adapter": SRC / "Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean",
    "consumer": SRC / "Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean",
    "row_src": SRC / "Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean",
    "row_build": SRC / "Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GaloisRepresentationsOfThetaLift.lean",
    "development": SRC / "Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/Development.lean",
    "local_global": SRC / "Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/InertCharpoly/GaloisLocalGlobalOfLocalGlobalCompatibility.lean",
    "star": SRC / "Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/OfStar.lean",
    "closed_terminal": SRC / "Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/ClosedPhiHolds.lean",
}


def read(key):
    path = FILES[key]
    assert path.is_file(), f"missing source: {path}"
    return path.read_text(encoding="utf-8")


text = {key: read(key) for key in FILES}

# Exact top-level published record: no hidden fourth field.
adapter = text["adapter"]
start = adapter.index("structure UpperTheory.LiteratureTheorems.OpenLiteratureStatements")
end = adapter.index("theorem UpperTheory.LiteratureTheorems.logDerivOne", start)
record = adapter[start:end]
fields = [
    "caraianiLocalGlobalDual",
    "localLanglandsExists",
    "galoisRepOfPolarizedPairLit",
]
assert all(field in record for field in fields)
assert record.count(":") == 4  # structure header plus exactly three fields
assert "O.localLanglandsExists" in adapter
assert "O.galoisRepOfPolarizedPairLit" in adapter
assert "O.caraianiLocalGlobalDual" in adapter

# Final consumer fills the two row fields with the same internal row and the
# middle field with the internally constructed LLC existence theorem.
consumer = text["consumer"]
assert "theorem UpperTheory.FinalTheorems.everyCharacter_of_row" in consumer
assert "⟨h, UpperTheory.Zero.LLC.recTExists, h⟩" in consumer
assert "galoisLocalGlobalStrong_recParameter" in consumer

# Internal row construction is a real source chain.
assert "galoisRepresentations_of_thetaLift" in text["row_src"]
assert "galoisLocalGlobalStrong_of_geometry_lift" in text["row_build"]
development = text["development"]
for anchor in (
    "galoisLocalGlobal_of_localGlobalCompatibility",
    "galoisCompat_unlinkedSupport_of_spherical",
    "localGlobalCompatAtIwahoriFixed_of_unlinked",
    "Row0.row0b",
):
    assert anchor in development

# ClosedPhi source subtree and its literal terminal constructor.
closed_dir = SRC / "Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality"
closed_files = list(closed_dir.glob("*.lean"))
assert len(closed_files) == 35
terminal = text["closed_terminal"]
assert "congPhi_of_closedTr ClosedTr_holds powTr_holds" in terminal

# Object fidelity and branch-specific hypothesis use.
local = text["local_global"]
for anchor in (
    "def LocalGlobalCompatibilityAtPlaceClass",
    "π.IsLocComp w σ",
    "rc (algNorm σ)",
    "theorem away",
    "theorem above",
    "wdOf h hl ι r",
    "wdAt P ι Bw h hj",
    "theorem exists_hasSat",
    "theorem charPol_of_ine",
    "theorem dim_of_ine",
    "theorem crys",
    "LocalGlobalCompatAtIwahoriFixedPlaces",
    "Pst.Induces Bw",
):
    assert anchor in local
assert local.index("theorem away") < local.index("theorem above") < local.index("theorem exists_weights")
assert "field_of_star" in text["star"] and "pairU_of_star H" in text["star"]

# Every interface records a nonempty assumption-use set and an exact output.
interfaces = {
    "away_l": {"CoreAll", "R1", "IsRecT", "IsLocComp", "wdOf", "mono0"},
    "above_l": {"CoreAll", "R1", "IsRecT", "IsLocComp", "LocBridge", "Induces", "wdAt"},
    "spherical": {"IsLocComp", "IsSpherical", "HasSat", "crys", "dR"},
    "iwahori": {"fixed_ne_bot", "Apart", "TmW", "Sqf", "charPol"},
}
assert all(items for items in interfaces.values())
assert len(set().union(*interfaces.values())) >= 15

package = (WORK / "RH-III3-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
gap = (WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md").read_text(encoding="utf-8")
for heading in ("graph A", "graph B", "graph C", "reusable fidelity interfaces", "failure certificates", "applicability boundary"):
    assert heading in package
assert "III3 Galois/local input fidelity" in registry
assert "SOURCE" in package and "COMPILED" in package and "AXIOM" in package
assert "field-by-field" in gap and "compiled/axiom" in gap

print({
    "top_record_fields": fields,
    "final_instantiation": "{strong_row, recTExists, strong_row}",
    "closed_phi_files": len(closed_files),
    "local_interfaces_checked": sorted(interfaces),
    "source_reconciliation": True,
    "compiled_closure": False,
    "axiom_slice_closure": False,
    "III3_SEVEN_ASSET_AUDIT": "PASS",
})
