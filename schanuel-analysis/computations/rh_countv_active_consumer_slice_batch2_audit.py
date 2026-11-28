"""Fixed-file checker for the A4 CountV active consumer slice, batch 2."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
SRC = Path(r"E:\schanuel\anthropic-rh-grh\lean-source")
CERT = WORK / "rh-countv-active-consumer-slice-batch2.json"
DOC = WORK / "RH-A4-COUNTV-ACTIVE-CONSUMER-SLICE-BATCH2.md"


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


data = json.loads(CERT.read_text(encoding="utf-8"))
assert data["audit_id"] == "A4_COUNTV_ACTIVE_CONSUMER_SLICE_BATCH2"
assert data["scope"]["mathematical_completion_claim"] is False

texts: dict[str, str] = {}
for row in data["source_files"]:
    path = SRC / row["path"]
    assert path.is_file(), path
    assert digest(path) == row["sha256"], path
    texts[row["path"]] = path.read_text(encoding="utf-8")


def source(suffix: str) -> str:
    matches = [text for path, text in texts.items() if path.endswith(suffix)]
    assert len(matches) == 1, suffix
    return matches[0]


window = source("DenseThresholdCases/WindowBoundOfLiteratureLevel.lean")
linked = source("DenseThresholdCases/LinkedUnlE.lean")
dense = source("DenseThresholdCases/CountVOf.lean")
abstract = source("UnitaryThreeDeformations/AbstractCount.lean")
host = source("UnitaryThreeDeformations/HostCount.lean")
selmer = source("UnitaryThreeDeformations/SelmerComplexFiniteAndEulerCharacteristic.lean")
base_wrapper = source("UnitaryThreeDeformations/CountVOf.lean")
final_u = source("HeightAndVanishing/FinalU.lean")

assert "count_v_of_printed_bound_k_reduced_unitary_lift hH hK hE.2" in window
assert "theorem count_v_of_printed_bound_k_reduced_unitary_lift" in linked
assert "countV_of_finiteness_duality_euler_host" in linked
for anchor in (
    "theorem UpperTheory.V.UnitaryThreeInertia.countV_of_finiteness_duality_euler_host",
    "exists_hostFrame",
    "hostFrame_locVan",
    "abstract_count hM hM'",
    "(hostFrame_count hLF hLT hLE hGF hGE hPT",
    "have hlen := vlen_le",
):
    assert anchor in dense

assert "theorem UpperTheory.V.UnitaryThreeInertia.abstract_count" in abstract
assert "exists_relations F hOk hLV hC" in abstract
assert "Abs.coord_count hM hM'" in abstract
assert "F.LocVan -> F.Count -> F.VanE" in abstract or "F.LocVan → F.Count → F.VanE" in abstract

assert "private theorem hc_count" in host
assert "theorem UpperTheory.V.UnitaryThreeInertia.hostFrame_count" in host
assert "have key := hc_count hO hV j" in host
for anchor in (
    "finrank_gradedPiece_and_complexConjugation_invariants",
    "selmerComplex_finite_and_euler_characteristic F j",
    "global_euler_characteristic_rationals_odd_prime",
    "local_euler_characteristic_rationals",
    "global_cohomology_finite_set",
):
    assert anchor in host

for anchor in (
    "private theorem cone",
    "private theorem quot",
    "theorem UpperTheory.selmerComplex_finite_and_euler_characteristic",
    "have key := @cone",
    "obtain ⟨fZ, eZ⟩ := quot",
    "F.selmerCohomologyQuotient j",
    "F.Ob j",
):
    assert anchor in selmer

# These files are import reachability only for this root.  Neither contains an
# exported CountV theorem or a body call to the active concrete producer.
assert "import Development.AutomorphicArithmetic.AutomorphicVarieties.UnitaryThreeDeformations.AbstractCount" in base_wrapper
assert "theorem UpperTheory.V.UnitaryThreeInertia.countV_of_finiteness_duality_euler_host" not in base_wrapper
assert "countV_of_finiteness_duality_euler_host" not in final_u
assert "count_v_of_printed_bound_k_reduced_unitary_lift" not in final_u

nodes = data["nodes"]
edges = data["edges"]
classes = {name: 0 for name in data["classifications"]}
for node in nodes:
    classes[node["classification"]] += 1
assert classes == {"actual_consequence": 21, "constructor_only": 2, "import_only": 2, "open": 3}
assert len(edges) == 20
assert sum(edge["classification"] == "constructor_only" for edge in edges) == 1
assert all(edge["classification"] != "import_only" for edge in edges)

result = data["result"]
assert result["source_direct_slice"] == "PASS"
assert result["selm_consumer_side"] == "PASS"
assert result["private_helper_compiled_join"] == "OPEN"
assert result["deep_compiled_axiom_closure"] == "OPEN"
assert result["field_projection_census"] == "OPEN"
assert result["batch2_overall"] == "PARTIAL"
assert result["completion_claim"] is False

doc = DOC.read_text(encoding="utf-8")
for anchor in (
    "hc_count -> selmerComplex_finite_and_euler_characteristic",
    "import reachability is not an active edge",
    "BATCH2_OVERALL=PARTIAL",
    "completion_claim=NONE",
):
    assert anchor in doc

print(f"source_files={len(texts)}")
print(f"nodes={len(nodes)} edges={len(edges)}")
for name in data["classifications"]:
    print(f"{name}={classes[name]}")
print("source_direct_slice=PASS")
print("selm_consumer_side=PASS")
print("private_helper_compiled_join=OPEN")
print("deep_compiled_axiom_closure=OPEN")
print("field_projection_census=OPEN")
print("BATCH2_OVERALL=PARTIAL")
print("completion_claim=NONE")
print("RH_COUNTV_ACTIVE_CONSUMER_SLICE_BATCH2=PASS")
