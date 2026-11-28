"""Audit the same-object boundary between T2 weighted data and T4 quotient.

PASS means that the no-go certificate agrees with the exact finite raw
calculations and the source documents.  It does not prove the missing bridge.
"""

from fractions import Fraction
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CERT_PATH = ROOT / "computations" / "t2_t4_weighted_gram_same_object.json"
DOC_PATH = ROOT / "T2-T4-WEIGHTED-GRAM-SAME-OBJECT-AUDIT.md"


def read(path: Path) -> str:
    assert path.is_file(), f"missing file: {path}"
    return path.read_text(encoding="utf-8")


def main() -> None:
    cert = json.loads(read(CERT_PATH))
    doc = read(DOC_PATH)

    assert cert["overall"] == "NO_GO_MISSING_OBJECT"
    raw = cert["finite_raw_packet"]
    assert raw["status"] == "CLOSED_INDEX_3_ISOGENY"
    assert raw["t4_map_shape"] == [144, 1164]
    assert raw["t4_constant_image_generator"] == 3
    assert raw["t2_raw_constant_image_generator"] == 1
    assert raw["rank_one_quotient_index"] == 3
    assert raw["inverse_denominator"] == 3
    assert not raw["transverse_determinant_is_charge"]

    leverage = Fraction(raw["raw_t2_leverage"])
    pullback = Fraction(raw["actual_pullback_quotient_gram"])
    euclidean = Fraction(raw["standard_actual_euclidean_quotient_gram"])
    assert pullback == 9 * leverage == Fraction(96951, 779)
    assert euclidean == Fraction(32317, 46740)
    assert pullback != euclidean

    fields = cert["weighted_bridge_fields"]
    expected_fields = {
        "integral_quotient",
        "basis",
        "metric",
        "filtration",
        "quantifiers",
        "charge_owner",
    }
    assert {entry["field"] for entry in fields} == expected_fields
    assert all(entry["status"] == "OPEN" for entry in fields)

    prefixes = cert["quantifier_prefixes"]
    assert prefixes["t2_local"] == "forall B>=5"
    assert "fixed q=2,A=1,B=1,L=2,K=3" in prefixes["t4_actual_evidence"]
    assert prefixes["required"] == "forall fixed admissible p, exists N0(p), forall N>=N0(p)"

    owners = cert["charge_owners"]
    assert owners["finite_raw"] == "original T4 a=3/D_fin"
    assert owners["forbidden_duplicate"] == "3^18 transverse full-source determinant"
    assert owners["weighted_global_owner"] is None

    clauses = cert["minimal_new_lemma"]["mandatory_clauses"]
    assert cert["minimal_new_lemma"]["name"] == "WeightedTerminalActualQuotientBridge"
    assert len(clauses) == 6 and len(set(clauses)) == 6
    assert not cert["gate_i_closed"]

    for anchor in (
        "NO_GO_MISSING_OBJECT",
        "CLOSED_INDEX_3_ISOGENY",
        "Gram_G_pull(Q_actual)=9*(32317/2337)=96951/779",
        "Gram_I(Q_actual)=32317/46740",
        "kappa_local <= 189696 j^7",
        "28-dimensional defect image",
        "for every fixed admissible p, there exists N0(p)",
        "WeightedTerminalActualQuotientBridge",
        "finite(S_N,p) divides D_fin(N,p)",
        "Schanuel Gate I consequence:               OPEN",
    ):
        assert anchor in doc, f"missing audit anchor: {anchor}"

    source_anchors = {
        "T2-ALL-PARITY-LOCAL-WEIGHTED-TERMINAL.md": (
            "kappa_local <= 189696j^7",
            "`WeightedTerminalEstimate(N)` remains open",
        ),
        "T4-ACTUAL-QUOTIENT-GRAM-INTERFACE.md": (
            "32317/46740",
            "same `M`, `E`, Smith group and constant consumer",
        ),
        "T4-ACTUAL-FINITE-CONTROLLED-ISOGENY.md": (
            "Gram_pull(Q_actual)=9*32317/2337=96951/779",
            "rank-one isogeny degree is 3",
            "3^18",
        ),
        "T2-DEFECT-JOINT-FILTRATION-INTERFACE.md": (
            "complete 28-dimensional defect image",
            "mixes all seven layers at once",
        ),
        "ONCE-PAID-DETERMINANT-TOWER-THEOREM.md": (
            "WeightedTerminalEstimate",
            "MetrizedAugmentedEndpointBridge",
        ),
    }
    for filename, anchors in source_anchors.items():
        source = read(ROOT / filename)
        for anchor in anchors:
            assert anchor in source, f"missing source anchor {filename}: {anchor}"

    print({
        "finite_raw_same_object_bridge": "CLOSED_INDEX_3_ISOGENY",
        "weighted_actual_quotient_bridge": "NO_GO_MISSING_OBJECT",
        "open_same_object_fields": len(fields),
        "minimal_new_lemma_clauses": len(clauses),
        "gate_i_closed": False,
        "T2_T4_WEIGHTED_GRAM_SAME_OBJECT_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
