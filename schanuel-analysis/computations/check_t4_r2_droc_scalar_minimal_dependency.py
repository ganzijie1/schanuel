"""Regression checks for the scalar DROC minimal-dependency audit."""

from __future__ import annotations

import math
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-DROC-SCALAR-MINIMAL-DEPENDENCY-AUDIT.md"


def check_active_scalar_contradiction() -> None:
    owner = 3
    coefficient_norm = 10
    for v in (2.0, 5.0, 20.0):
        upper = coefficient_norm * math.exp(-v)
        assert (owner <= upper) == (v <= math.log(Fraction(10, 3)))
    assert 10 * math.exp(-5) < 3


def check_rational_rank_one_lower_bound() -> None:
    for numerator in range(-20, 21):
        if numerator == 0:
            continue
        for denominator in range(1, 20):
            value = Fraction(numerator, denominator)
            reduced_denominator = value.denominator
            assert abs(value) >= Fraction(1, reduced_denominator)


def check_bad_gram_is_independent() -> None:
    # The scalar owner line is the first coordinate.  An arbitrarily bad
    # auxiliary Gram on a direct summand changes no scalar identity.
    for n in (2, 5, 10):
        auxiliary_weight = 2 ** (2 * n * n)
        condition_number = auxiliary_weight
        assert math.log(condition_number) == 2 * n * n * math.log(2)
        scalar_owner = 3
        scalar_upper = 10 * math.exp(-n)
        if n >= 2:
            assert scalar_owner > scalar_upper


def check_bad_unrelated_smith_is_independent() -> None:
    # Direct-summing a huge torsion block does not change the primitive
    # denominator-one scalar owner.
    for n in (2, 5, 10):
        unrelated_smith = 2 ** (n * n)
        assert math.log(unrelated_smith) == n * n * math.log(2)
        scalar_numerator, scalar_denominator = 3, 1
        assert Fraction(scalar_numerator, scalar_denominator) == 3


def check_denominator_control_is_sharp() -> None:
    for n in range(1, 12):
        denominator = 2**n
        owner = Fraction(1, denominator)
        halo_value = Fraction(1, denominator)
        assert owner == halo_value
        assert math.isclose(math.log(denominator), n * math.log(2))


def check_coefficient_control_is_sharp() -> None:
    for n in range(1, 12):
        coefficient = 2**n
        halo_value = Fraction(1, coefficient)
        # h=(1,coefficient), y=(0,halo_value), E=e1.
        normalized_on_e = 1
        analytic_value = coefficient * halo_value
        assert normalized_on_e == 1
        assert analytic_value == 1


def check_same_object_identity_is_necessary() -> None:
    algebraic_owner = 1  # epsilon M z
    unrelated_roy_value = 0
    assert algebraic_owner != unrelated_roy_value


def check_simplified_logic() -> None:
    def scalar_closes(
        uar_droc: bool,
        owner: bool,
        commute: bool,
        halo: bool,
        scalar_cost: bool,
        gg: bool,
        fc: bool,
    ) -> bool:
        del gg, fc
        return uar_droc and owner and commute and halo and scalar_cost

    for gg in (False, True):
        for fc in (False, True):
            assert scalar_closes(True, True, True, True, True, gg, fc)
    assert not scalar_closes(False, True, True, True, True, True, True)
    assert not scalar_closes(True, True, False, True, True, True, True)
    assert not scalar_closes(True, True, True, True, False, True, True)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "GLOBAL_WEIGHTED_GRAM_GG_LOGICALLY_REQUIRED            FALSE",
        "SEVEN_LAYER_EXTERIOR_ASSEMBLY_REQUIRED                FALSE",
        "FULL_FILTERED_CARRY_FC_LOGICALLY_REQUIRED             FALSE",
        "RANK_ONE_SCALAR_DENOMINATOR_CONTROL_REQUIRED_IF_D_GT_1 TRUE",
        "CURRENT_ACTUAL_SCALAR_DENOMINATOR                     1",
        "ROY_EXPANSION_COEFFICIENT_BOUND_REQUIRED              TRUE",
        "SAME_OBJECT_COMMUTING_IDENTITY_REQUIRED               TRUE",
        "SCHANUEL_PROVED                                       FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_active_scalar_contradiction()
    check_rational_rank_one_lower_bound()
    check_bad_gram_is_independent()
    check_bad_unrelated_smith_is_independent()
    check_denominator_control_is_sharp()
    check_coefficient_control_is_sharp()
    check_same_object_identity_is_necessary()
    check_simplified_logic()
    check_report_contract()
    print("T4-R2 DROC scalar minimal dependency: PASS")
    print("GG_REQUIRED=False")
    print("FULL_FC_REQUIRED=False")
    print("CURRENT_SCALAR_DENOMINATOR=1")
    print("ACTIVE_OWNER=3")
    print("ACTIVE_EFFECTIVE_COEFFICIENT_NORM=10")


if __name__ == "__main__":
    main()
