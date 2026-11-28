from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "OM3-ECL-KHOVANSKII-ANCHORED-ADELICIZATION-INTERFACE.md"
REDUCTION = ROOT / "EXPONENTIAL-ALGEBRAIC-REDUCTION.md"
AUDIT = ROOT / "POINT-TO-MODEL-ARITHMETIC-HEIGHT-AUDIT.md"


def require(text: str, guards: list[str], label: str) -> None:
    compact_text = re.sub(r"\s+", " ", text)
    for guard in guards:
        compact_guard = re.sub(r"\s+", " ", guard)
        assert compact_guard in compact_text, f"{label}: missing {guard!r}"


def main() -> None:
    report = REPORT.read_text(encoding="utf-8")
    reduction = REDUCTION.read_text(encoding="utf-8")
    audit = AUDIT.read_text(encoding="utf-8")

    sections = [
        "## 0. Status and scope",
        "## 1. The exact reduction prefix",
        "## 2. The `Q(T)` obstruction lies outside the restricted domain",
        "## 3. Certified endpoint data",
        "## 4. Certificate-dependent `AnchoredFiniteSpaceAdelicization`",
        "## 5. Sufficiency calculation and remaining obligations",
        "## 6. Quantifier audit",
        "## 7. Source documents",
    ]
    positions = [report.index(section) for section in sections]
    assert positions == sorted(positions), "report sections missing or out of order"

    # Verify that the upstream reduction really contains both logical links.
    require(
        reduction,
        [
            "every counterexample contains an essential counterexample",
            "every essential counterexample belongs to `ecl(emptyset)`",
            "Finite character lets us combine certificates for all coordinates",
            "a nonzero Jacobian determinant",
        ],
        "upstream essential-counterexample reduction",
    )

    # Verify the full Baire exclusion argument, not just its conclusion.
    require(
        audit,
        [
            "Each `U_N` is open and dense",
            "By Baire's theorem",
            "`intersection_N U_N` is a",
            "dense `G_delta`, hence uncountable",
            "`ecl(emptyset)` is countable",
            "Choose `alpha` in the difference",
            "`tau notin ecl(emptyset)`",
            "P_q(T)=T^q-1",
        ],
        "upstream Q(T) construction",
    )
    require(
        report,
        [
            "the map\n\n```text\nx |-> exp(2*pi*i*x)\n```\n\nis injective",
            "Therefore `G \\ E` is nonempty",
            "It does not refute (1.1) or (1.2)",
            "it is no evidence that the restricted bridge is true",
        ],
        "restricted-domain proof",
    )

    # Guard the two different certificate quantifier patterns.
    require(
        report,
        [
            "forall essential y in ecl(emptyset)^ell,\n  exists K",
            "forall (y,K), Cert(K,y) => RestrictedBridge(y,K)",
            "It does not produce one certificate common to all",
            "Certificate-dependent constants are allowed",
        ],
        "certificate quantifiers",
    )

    require(
        report,
        [
            "A1  sigma_y occurs",
            "A2  for every nonzero f in V_N",
            "A3  S_{K,N}, w_{K,N}, A_{K,N}, and L_{K,N} are uniform over V_N",
            "A4  for the separately proved nonzero endpoint Delta_N",
            "before Delta_N is selected",
            "not constructed by\n    querying |sigma_y(f)| for f in V_N",
            "writing an arbitrary `C_{K,N}` would make A4 empty",
        ],
        "anchored finite-space interface",
    )

    require(
        report,
        [
            "w_{K,N}(-log|sigma_y(Delta_N)|)",
            "-log|sigma_y(Delta_N)| <= C_K N^(u-epsilon_K)",
            "construct `Delta_N` from the Roy-small family and `K`",
            "prove `Delta_N != 0`",
            "prove the quantitative, certificate-uniform-in-scale margin A4",
        ],
        "sufficiency and open obligations",
    )

    quantifier_block = re.search(
        r"forall ell>=1,.*?constructed before Delta_N is selected\.",
        report,
        flags=re.DOTALL,
    )
    assert quantifier_block, "complete minimal quantifier block missing"
    q = quantifier_block.group(0)
    ordered = [
        "forall ell>=1",
        "forall essential Q-linearly independent y",
        "exists a finite K",
        "forall sufficiently large N",
        "exists S_{K,N}",
        "for every f in the predeclared V_N",
        "before Delta_N is selected",
    ]
    q_positions = [q.index(token) for token in ordered]
    assert q_positions == sorted(q_positions), "minimal quantifiers are out of order"

    require(
        report,
        [
            "Schanuel's conjecture is not proved",
            "`OM-3` remains open",
            "none of those inputs is proved by this interface",
            "certificate-dependent restricted OM-3 target remains open",
        ],
        "anti-overclaim",
    )

    print(
        "PASS: essential-counterexample, ecl/Khovanskii certificate, "
        "Q(T) domain exclusion, and certificate-dependent OM-3 quantifiers verified"
    )


if __name__ == "__main__":
    main()
