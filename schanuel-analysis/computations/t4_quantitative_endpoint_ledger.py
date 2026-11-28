"""Regression checker for the quantitative endpoint exponent ledger."""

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

    assert max(1, t0, 2 * t1) < min(s0, 2 * s1)
    assert max(s0, s1 + t1) < u < (1 + t0 + t1) / 2
    assert (
        min(s0, 2 * s1) - max(1, t0, 2 * t1),
        u - max(s0, s1 + t1),
        (1 + t0 + t1) / 2 - u,
    ) == (Fraction(2, 25), Fraction(7, 100), Fraction(1, 20))
    known_exponents = {
        "coefficient_height": Fraction(1),
        "multiplier_evaluation": max(e, t0, t1),
        "spencer_conversion": max(t0, t1),
        "euler_hadamard": 2 * t1,
        "relation_clearing": t0,
    }
    assert all(exponent < u for exponent in known_exponents.values())

    doc = (ROOT / "T4-EVALUATED-ENDPOINT-DESCENT.md").read_text(encoding="utf-8")
    anchors = [
        "B_raw(N)",
        "H_change(N)",
        "B_eval(N) <= B_raw(N)+H_change(N)",
        "log ||U_N^(+-1)||_(1->1)=o(N^u)",
        "No saturated-target basis occurs",
    ]
    missing = [anchor for anchor in anchors if anchor not in doc]
    assert not missing, f"missing quantitative ledger anchors: {missing}"

    extension_doc = (
        ROOT / "T2-T4-AUGMENTED-EXTENSION-BLOCK-REDUCTION.md"
    ).read_text(encoding="utf-8")
    extension_anchors = [
        "D_fin C_N=P_N X'_N+Y'_N R_N",
        "lambda_raw Y'_N+D_fin lambda_ext=0",
        "O_p(A log(A+B+2))=o(N^u)",
        "It is not recomputed on `diag(P_N,R_N)`",
    ]
    missing_extension = [
        anchor for anchor in extension_anchors if anchor not in extension_doc
    ]
    assert not missing_extension, (
        f"missing controlled-isogeny anchors: {missing_extension}"
    )

    print(
        {
            "admissible_tuple": {
                "t0": str(t0), "t1": str(t1), "s0": str(s0),
                "s1": str(s1), "u": str(u), "e": str(e),
            },
            "known_cost_exponents": {k: str(v) for k, v in known_exponents.items()},
            "all_known_costs_subcritical": True,
            "transferred_projector_augmentation": "proved_by_chain_map_and_support",
            "unique_missing_supplier": (
                "emit_complete_endpoint_extension_and_"
                "subcritical_labelled_contraction_height"
            ),
            "finite_factor_recharged_after_isogeny": False,
        }
    )


if __name__ == "__main__":
    main()
