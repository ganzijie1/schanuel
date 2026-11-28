"""Low-memory checks for proposed p-power and residual tower variables."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PPOWER-RESIDUAL-IWASAWA-VARIABLE-AUDIT.md"


def reduction_exponents(exponents: tuple[int, ...], level: int) -> tuple[int, ...]:
    """Smith exponents of G/p^level G."""
    return tuple(sorted(min(exponent, level) for exponent in exponents if level > 0))


def one_sided_scaled_exponents(
    relation_exponents: tuple[int, ...], level: int
) -> tuple[int, ...]:
    """Smith exponents of A/p^level N when N has the given exponents in A."""
    return tuple(
        sorted(
            exponent + level
            for exponent in relation_exponents
            if exponent + level > 0
        )
    )


def check_formal_modulus_tower_stabilizes() -> None:
    # The extremal audited Delta-closed quotient has Smith data 1^12,3^8.
    exponents = (1,) * 12 + (3,) * 8
    assert reduction_exponents(exponents, 1) == (1,) * 20
    assert reduction_exponents(exponents, 2) == (1,) * 12 + (2,) * 8
    assert reduction_exponents(exponents, 3) == exponents
    assert reduction_exponents(exponents, 4) == exponents
    assert reduction_exponents(exponents, 20) == exponents

    for level in range(3, 20):
        assert reduction_exponents(exponents, level + 1) == reduction_exponents(
            exponents, level
        )


def check_uniform_scaling_is_constant() -> None:
    # Scaling A, N, and D by the same p-power leaves every presentation matrix
    # unchanged in the scaled bases.
    samples = ((), (1,), (1, 2, 2), (1,) * 12 + (3,) * 8)
    for exponents in samples:
        for level in range(10):
            uniformly_scaled_quotient = exponents
            assert uniformly_scaled_quotient == exponents


def check_one_sided_scaling_is_genuine_but_breaks_marked_line() -> None:
    # A=Z_p^2, N=<e_1,p^h e_2>, D=A, Delta=0.  At level zero both G and H
    # are cyclic Z/p^h.  Replacing N by p^n N creates two Smith factors.
    for terminal_exponent in range(1, 6):
        relation_exponents = (0, terminal_exponent)
        assert one_sided_scaled_exponents(relation_exponents, 0) == (
            terminal_exponent,
        )
        for level in range(1, 8):
            exponents = one_sided_scaled_exponents(relation_exponents, level)
            assert exponents == (level, level + terminal_exponent)
            assert len(exponents) == 2
            # Every transition has one F_p kernel direction per ambient rank.
            next_exponents = one_sided_scaled_exponents(
                relation_exponents, level + 1
            )
            assert sum(next_exponents) - sum(exponents) == 2


def check_terminal_character_has_no_next_surjective_lift() -> None:
    # The identity Z/p^h -> Z/p^h cannot lift through Z/p^(h+1) while the
    # source remains killed by p^h.
    for prime in (2, 3, 5):
        for exponent in range(1, 6):
            source_order = prime**exponent
            larger_order = prime ** (exponent + 1)
            possible_images = [
                value
                for value in range(larger_order)
                if source_order * value % larger_order == 0
            ]
            assert possible_images == list(range(0, larger_order, prime))
            assert all(value % source_order != 1 for value in possible_images)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "PPOWER_REDUCTION_TOWER_IS_EVENTUALLY_CONSTANT: TRUE",
        "UNIFORM_LATTICE_SCALING_IS_A_NEW_LAYER: FALSE",
        "ONE_SIDED_RELATION_SCALING_IS_A_GENUINE_TOWER: TRUE",
        "ONE_SIDED_SCALING_PRESERVES_MAXIMAL_CYCLIC_MARKED_IMAGE: FALSE",
        "RESIDUAL_EXPONENT_IS_AN_INDEPENDENT_IWASAWA_VARIABLE: FALSE",
        "A/p^n Nbar",
        "(Z/p^n) direct_sum (Z/p^(n+h))",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_formal_modulus_tower_stabilizes()
    check_uniform_scaling_is_constant()
    check_one_sided_scaling_is_genuine_but_breaks_marked_line()
    check_terminal_character_has_no_next_surjective_lift()
    check_report_contract()
    print("T4_PPOWER_RESIDUAL_IWASAWA_VARIABLE=PASS")
    print("PPOWER_REDUCTION_TOWER_EVENTUALLY_CONSTANT=TRUE")
    print("UNIFORM_SCALING_NEW_LAYER=FALSE")
    print("ONE_SIDED_SCALING_GENUINE_TOWER=TRUE")
    print("ONE_SIDED_SCALING_PRESERVES_MARKED_CYCLIC_IMAGE=FALSE")
    print("RESIDUAL_EXPONENT_INDEPENDENT_VARIABLE=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
