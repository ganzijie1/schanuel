from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "T2-DISCRETE-LEVINSON-SUPPLIER-AUDIT.md"

text = DOC.read_text(encoding="utf-8")

for token in (
    "LITERATURE SUPPLIER IDENTIFIED; T2 INPUT THEOREM NOT YET PROVED",
    "10.1002/sapm1987773195",
    "10.1080/10236190500489897",
    "10.1080/10236198.2012.738676",
    "invertible non-diagonal P(e,z)         no",
    "four-difference-stable remainder        no",
    "JointRegularSingularReduction",
    "DiscreteLevinsonPropagation",
    "Neither layer\ncurrently proves the depth-one Casoratian normal form, Gate I, or Schanuel",
):
    assert token in text, token

assert text.count("https://doi.org/") == 3

print(
    {
        "primary_sources": 3,
        "regular_singular_reduction_proved": False,
        "levinson_applicable_to_actual_t2": False,
        "T2_DISCRETE_LEVINSON_SUPPLIER_AUDIT": "PASS",
    }
)
