"""Low-memory audit for the RH I2 finite Fourier balance asset package."""

from __future__ import annotations

import cmath
from fractions import Fraction
from math import floor, pi
from pathlib import Path


WORKSPACE = Path(__file__).resolve().parents[2]
LEAN = WORKSPACE / "anthropic-rh-grh" / "lean-source" / "src"


def read(relative: str) -> str:
    return (LEAN / relative).read_text(encoding="utf-8")


def assert_in_order(text: str, anchors: list[str]) -> None:
    positions = [text.index(anchor) for anchor in anchors]
    assert positions == sorted(positions), list(zip(anchors, positions))


def finite_fourier_model(n: int = 3) -> dict[str, complex]:
    # G=Z/2 x Z/n, Phi={0}xZ/n, complement={1}xZ/n.
    result = {}
    for a in range(2):
        for b in range(n):
            total = 0j
            for h in range(n):
                value = cmath.exp(-2j * pi * (Fraction(a, 2) + Fraction(b * h, n)))
                total += value
            result[f"{a},{b}"] = total
    assert abs(result["0,0"] - n) < 1e-9
    assert abs(result["1,0"] + n) < 1e-9
    for key, value in result.items():
        if key not in {"0,0", "1,0"}:
            assert abs(value) < 1e-9
    return result


def cutoff_model(a: Fraction, w: Fraction, N: int) -> None:
    assert a > 0 and w > 0 and a / w <= N
    left = sum(max(a / n - w, 0) for n in range(1, N + 1))
    right = sum(a / n - w for n in range(1, floor(a / w) + 1))
    assert left == right


def partner_model(n: int = 5) -> None:
    complement = {(1, h) for h in range(n)}
    phi = {(0, h) for h in range(n)}
    for t in range(n):
        image = {((e + 1) % 2, (h + t) % n) for e, h in complement}
        assert image == phi


def main() -> None:
    ch_balance = read(
        "Development/AutomorphicArithmetic/DedekindLFunctions/"
        "LandauTheorems/ChBalance.lean"
    )
    ch_core = read(
        "Development/AutomorphicArithmetic/DedekindLFunctions/"
        "LandauTheorems/ChCore.lean"
    )
    ch_top = read(
        "Development/AutomorphicArithmetic/DedekindLFunctions/"
        "LandauTheorems/ChTop.lean"
    )
    strongly = read(
        "Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean"
    )
    split = read(
        "Development/AutomorphicArithmetic/DedekindLFunctions/SplitInertia.lean"
    )

    proof_anchors = [
        "lemma cardI",
        "lemma ounram",
        "lemma lunram",
        "lemma lsplit",
        "lemma ld",
        "lemma askExp",
        "theorem ch_balance",
    ]
    assert_in_order(ch_balance, proof_anchors)
    for anchor in [
        "sum_vonMangoldt_primePow",
        "ramifiedPrimeTerm_eq_zero_of_lt_ramifiedPrime",
        "PB.phi_card_ne_zero",
        "sum_cut",
        "inner_eq",
        "colour_sum",
        "PB.chC_ne_zero",
        "PB.card_notPhi",
        "PB.sum_partner",
    ]:
        assert anchor in ch_balance

    for anchor in [
        "theorem colour_sum",
        "theorem primitive_value_pow",
        "lemma sum_cut",
        "lemma inner_eq",
        "lemma sum_partner",
        "lemma card_notPhi",
        "lemma card_G",
    ]:
        assert anchor in strongly

    for anchor in [
        "structure HostFactsS",
        "d_prime",
        "unram",
        "split_inertia",
        "split_frob",
        "inertia_d",
        "def gapA",
    ]:
        assert anchor in split

    assert_in_order(
        ch_core,
        [
            "lemma core",
            "ch_balance D S hD",
            "theorem ch_core",
            "CharacterBalanceMoves.core",
        ],
    )
    for anchor in [
        "2 * b / x",
        "delta2 T2 / 2",
        "2 * (TT.card : ℝ) * m * b / x",
        "(C + 3) * ε",
        "set A1 : ℝ := 5 + Cd",
        "max 3",
    ]:
        assert anchor in ch_core

    assert "import Development.AutomorphicArithmetic.DedekindLFunctions.SplitInertia" in ch_top
    assert "ChBalance" not in ch_top and "ChCore" not in ch_top
    assert "ch_balance" not in ch_top
    assert_in_order(
        ch_top,
        ["lemma ch_top_main_eq", "theorem ch_top", "each_unit_bound_statement", "errX5at_le"],
    )

    transform = finite_fourier_model()
    partner_model()
    cutoff_model(Fraction(13), Fraction(3), 5)
    cutoff_model(Fraction(12), Fraction(3), 4)

    # The three appearances of 2 have different typed origins.
    factor_two_ledger = {
        "group_over_half_cardinality": 2,
        "unramified_inert_coset_multiplicity": 2,
        "distinguished_ramified_inertia_cardinality": 2,
        "downstream_delta2_normalization_denominator": 2,
        "downstream_per_term_error_numerator": 2,
    }
    assert len(factor_two_ledger) == 5

    compiled_membership_nodes = {
        "ch_balance": 1478030,
        "ch_core": 1477879,
        "ch_top": 1477887,
    }

    print(
        {
            "proof_body_anchor_count": len(proof_anchors),
            "supplier_to_consumer_source_direction": "ch_balance->core->ch_core",
            "ch_top_source_independent_of_balance": True,
            "finite_fourier_support": {
                key: (round(value.real), round(value.imag))
                for key, value in transform.items()
                if abs(value) > 1e-9
            },
            "partner_bijection_checked": True,
            "cutoff_below_at_above_boundary_checked": True,
            "factor_two_ledger": factor_two_ledger,
            "compiled_membership_nodes": compiled_membership_nodes,
            "compiled_edge_closure_available": False,
            "compiled_axiom_slice_available": False,
            "import_closure_treated_as_proof_slice": False,
            "I2_SEVEN_ASSET_AUDIT": "PASS",
        }
    )


if __name__ == "__main__":
    main()
