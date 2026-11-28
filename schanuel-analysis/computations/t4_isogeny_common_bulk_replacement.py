"""Small exact checks for the isogeny common-bulk replacement theorem.

This checks only the abstract theorem and its sharp counterexamples.  It does
not claim that the current production B/R cones satisfy the required
nullhomotopy or cyclic-consumer hypotheses.
"""

from __future__ import annotations

from math import gcd, log

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def nonzero_smith_factors(matrix: sp.MatrixBase) -> list[int]:
    smith = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(smith[i, i])) for i in range(min(smith.shape)) if smith[i, i]]


def strict_isogeny_cone(rank: int, exponent: int) -> dict:
    """Degree-zero C=D=Z^rank, F=N id, G=id."""

    identity = sp.eye(rank)
    f = exponent * identity
    g = identity

    # For Cone(F): K_1=C -> K_0=D.  The degree +1 homotopy is s_0=G.
    assert g * f == exponent * identity
    assert f * g == exponent * identity

    factors = nonzero_smith_factors(f)
    assert factors == [exponent] * rank
    order = 1
    for value in factors:
        order *= value
    assert order == exponent**rank
    return {
        "rank": rank,
        "annihilator": exponent,
        "smith_factors": factors,
        "torsion_order": order,
    }


def cyclic_consumer(rank: int, exponent: int) -> dict:
    """Sum coordinates (Z/N)^r -> Z/N is one cyclic consumer."""

    row = sp.ones(1, rank)
    # One coefficient is a unit modulo N, so the image is all Z/N.
    image_order = exponent // gcd(exponent, gcd(*(int(x) for x in row)))
    full_order = exponent**rank
    kernel_order = full_order // image_order
    assert image_order == exponent
    assert kernel_order == exponent ** (rank - 1)
    return {
        "combined_target": f"Z/{exponent}Z",
        "image_order": image_order,
        "kernel_order": kernel_order,
        "consumer_charge": log(image_order),
        "full_determinant_charge": log(full_order),
    }


def denominator_only_counterexample(multiplier: int) -> dict:
    """J=[m] is rationally invertible and integral, but Cone(J) has m-torsion."""

    j = sp.Matrix([[multiplier]])
    clearance = 1
    assert all(sp.denom(value) == 1 for value in j)
    factors = nonzero_smith_factors(clearance * j)
    assert factors == [multiplier]
    assert multiplier > clearance
    return {
        "forward_clearance": clearance,
        "cone_homology_exponent": multiplier,
        "clearance_controls_exponent": False,
    }


def main() -> None:
    exponent = 3
    small = strict_isogeny_cone(rank=1, exponent=exponent)
    large = strict_isogeny_cone(rank=5, exponent=exponent)
    consumer = cyclic_consumer(rank=5, exponent=exponent)
    denominator_failure = denominator_only_counterexample(multiplier=5)

    assert small["annihilator"] == large["annihilator"] == exponent
    assert small["torsion_order"] == exponent
    assert large["torsion_order"] == exponent**5
    assert consumer["image_order"] == exponent
    assert consumer["kernel_order"] > 1
    assert consumer["consumer_charge"] < consumer["full_determinant_charge"]

    print(
        {
            "strict_two_sided_N_inverse_contracts_cone_by_N": True,
            "rank_one_example": small,
            "rank_five_example": large,
            "fixed_exponent_does_not_bound_full_order": True,
            "single_cyclic_consumer": consumer,
            "kernel_invisibility_is_an_independent_obligation": True,
            "denominator_only_counterexample": denominator_failure,
            "current_BR_cones_checked_for_N_nullhomotopy_here": False,
            "current_BR_cyclic_consumer_binding_checked_here": False,
            "T4_ISOGENY_COMMON_BULK_REPLACEMENT": "PASS",
        }
    )


if __name__ == "__main__":
    main()
