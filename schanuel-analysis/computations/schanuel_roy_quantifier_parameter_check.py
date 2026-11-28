"""Exact rational audit of the Roy tuple and Schanuel quantifier ledger."""

from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main():
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    e = Fraction(49, 40)

    left = max(Fraction(1), t0, 2 * t1)
    middle = min(s0, 2 * s1)
    lower_u = max(s0, s1 + t1)
    upper_u = (1 + t0 + t1) / 2
    assert left < middle
    assert lower_u < u < upper_u
    assert (middle - left, u - lower_u, upper_u - u) == (
        Fraction(2, 25), Fraction(7, 100), Fraction(1, 20)
    )

    costs = {
        "coefficient_height": Fraction(1),
        "multiplier_evaluation": e,
        "relation_and_spencer": t0,
        "euler_hadamard": 2 * t1,
    }
    assert all(value < u for value in costs.values())
    assert max(t0, t1) < s0

    doc = (ROOT / "SCHANUEL-ROY-QUANTIFIER-PARAMETER-CLOSURE.md").read_text(
        encoding="utf-8"
    )
    required = [
        "for every integer N>=N_0",
        "not a subsequence",
        "H_change(N)=o(N^u)",
        "WeightedTerminalEstimate(N)",
        "local terminal rank and polynomial weighted Pluecker",
        "same `Q_N,a_N`",
    ]
    missing = [anchor for anchor in required if anchor not in doc]
    assert not missing, missing

    integration = (ROOT / "RH-TENSOR-SCHANUEL-INTEGRATION-2026-11-25.md").read_text(
        encoding="utf-8"
    )
    assembly = (ROOT / "ROY-PRODUCT-FORMULA-ASSEMBLY-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "A ~ N^1.2,  B ~ N^0.6" in integration
    assert "smallness exponent u ~ 1.35" in integration
    assert "against `N^1.35`" in assembly
    obsolete_tuple = "t_1=1/2,  s_0=5/4,  s_1=13/20,  u=13/10"
    assert all(obsolete_tuple not in text for text in (doc, integration, assembly))

    print({
        "tuple": tuple(map(str, (t0, t1, s0, s1, u))),
        "strict_margins": ("2/25", "7/100", "1/20"),
        "known_cost_exponents": {name: str(value) for name, value in costs.items()},
        "quantifier_sequence": "all sufficiently large integers N",
        "uniform_in_ell_required": False,
        "cross_document_parameter_ledger": "PASS",
        "remaining_structural_suppliers": (
            "T2_global_weighted_terminal_same_object",
            "subcritical_augmented_chain_change_U_N",
            "same_CommonRoyCertificate_identification",
        ),
    })


if __name__ == "__main__":
    main()
