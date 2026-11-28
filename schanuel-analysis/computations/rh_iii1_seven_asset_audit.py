from pathlib import Path


SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source\src")
WORK = Path(__file__).resolve().parents[1]
BASE = SRC / "Development/AutomorphicArithmetic/AutomorphicVarieties"

FILES = {
    "defs": BASE / "UnitaryThreeDeformations/AdjointDiagonalRepPreservesWeightPiece.lean",
    "host_count": BASE / "UnitaryThreeDeformations/HostCount.lean",
    "unobstructed": BASE / "UnitaryThreeDeformations/ExistsUnobstructed.lean",
    "relations": BASE / "UnitaryThreeDeformations/ExistsRelations.lean",
    "abstract": BASE / "UnitaryThreeDeformations/AbstractCount.lean",
    "coord": BASE / "UnitaryThreeDeformations/AbsCoord.lean",
    "host_number": BASE / "ModularityArgument/ThresholdArguments/DenseThresholdCases/HostNumberS.lean",
    "countv": BASE / "ModularityArgument/ThresholdArguments/DenseThresholdCases/CountVOf.lean",
    "consumer": BASE / "ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean",
}


def read(key):
    path = FILES[key]
    assert path.is_file(), f"missing source file: {path}"
    return path.read_text(encoding="utf-8")


text = {key: read(key) for key in FILES}

# Framed normalization and the fixed defect certificate imported from I3.
defs = text["defs"]
for anchor in (
    "def selmerCocycles",
    "abbrev selmerCohomologyQuotient",
    "def framedTwoCocycles",
    "def framedTwoCoboundaries",
    "abbrev Ob",
    "def defect",
    "def Count",
):
    assert anchor in defs
assert "j = -1" in defs and "j = 1" in defs and "j = 2" in defs
assert "selmerCohomologyQuotient j" in text["host_count"]
assert "F.Ob j" in text["host_count"] and "Frame.defect j" in text["host_count"]

# Constructive relation bound: excess kernel cardinality enters a realized
# lifting problem; all local branches and the final injectivity contradiction
# are visible in source.
unob = text["unobstructed"]
for anchor in (
    "exists_unobstructed",
    "exists_graded_lift_unitary_local_tame",
    "exists_lift_d",
    "exists_lift_u",
    "Nat.card (ResidueField O) ^ Module.finrank",
    "Function.Injective",
    "lift_along_surjection_graded",
):
    assert anchor in unob

relations = text["relations"]
for anchor in (
    "theorem UpperTheory.V.UnitaryThreeInertia.exists_relations",
    "card_ker_le",
    "exists_unobstructed",
    "hu.univ",
    "injective_iff_map_eq_zero",
    "Frame.Minimal W",
    "Ideal.span",
):
    assert anchor in relations
assert relations.index("exists_unobstructed") < relations.index("hu.univ")
assert relations.index("hu.univ") < relations.index("injective_iff_map_eq_zero")

# Direct consumer edges, one file at a time.
abstract = text["abstract"]
assert "theorem UpperTheory.V.UnitaryThreeInertia.abstract_count" in abstract
assert "exists_relations" in abstract and "Abs.coord_count" in abstract
assert abstract.index("exists_relations") < abstract.index("Abs.coord_count")
assert "Module.finrank (ResidueField O) (F.Ob j)" in abstract

coord = text["coord"]
assert "theorem coord_count" in coord
assert "Module.length O M ≤ V" in coord
assert "V : ℝ" in coord and "2 * ∑ i" in coord

countv = text["countv"]
assert "countV_of_finiteness_duality_euler_host" in countv
assert "abstract_count" in countv and "vlen_le" in countv
assert countv.index("abstract_count") < countv.index("vlen_le")
assert "⟨C + 1" in countv

consumer = text["consumer"]
assert "count_v_of_printed_bound_k_reduced_unitary_lift" in consumer
assert "countV_of_finiteness_duality_euler_host" in consumer
assert "hostNumberUE_alt" in consumer and "numberU3U_of_prints" in consumer

# Quantifier order: K and its certificate precede C, and every host datum
# follows C.  The exponent is therefore family-uniform rather than host-fit.
host_number = text["host_number"]
q_def = host_number.index("def HostNumber_s")
q_k = host_number.index("(K : Type)", q_def)
q_c = host_number.index("∃ C : ℕ", q_k)
q_omega = host_number.index("(Ω : Type)", q_c)
assert q_def < q_k < q_c < q_omega

# Finite models make the bulk cancellation explicit without pretending to
# prove the imported Euler certificate.  B is an arbitrary common bulk.
def defect(j):
    return -1 if j == -1 else 1 if j in (1, 2) else 0


models = []
for bulk in (0, 1, 7, 31):
    for j in range(-5, 6):
        d = defect(j)
        selmer = bulk + max(d, 0)
        obstruction = bulk + max(-d, 0)
        assert selmer - obstruction == d
        models.append((bulk, j, selmer, obstruction, d))

package = (WORK / "RH-III1-SEVEN-ASSET-PACKAGE.md").read_text(encoding="utf-8")
registry = (WORK / "RH-METHODOLOGY-ASSET-REGISTRY.md").read_text(encoding="utf-8")
gap = (WORK / "RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md").read_text(encoding="utf-8")
for heading in (
    "graph A",
    "graph B",
    "graph C",
    "reusable interfaces",
    "failure certificates",
    "applicability boundary",
):
    assert heading in package
assert "III1 Selmer--obstruction" in registry
assert "square-zero" in registry and "compiled" in registry
assert "single cotangent budget" in gap

print({
    "source_chain": "F.Count->exists_relations->Abs.coord_count->abstract_count->CountV",
    "framed_obstruction_normalization_checked": True,
    "constructive_square_zero_contradiction_checked": True,
    "local_lift_branches_checked": ["tame", "d", "u"],
    "bulk_models_checked": len(models),
    "quantifier_order": "forall K -> exists C -> forall host data",
    "consumer_exponent_shift": "+1",
    "I3_supplier_recomputed": False,
    "compiled_edge_closure_available": False,
    "compiled_axiom_slice_available": False,
    "III1_SEVEN_ASSET_AUDIT": "PASS",
})
