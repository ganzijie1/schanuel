"""Validate the finite data required by the pointed-AJR closure theorem.

The checker verifies bookkeeping obligations only; it does not certify the
mathematical truth of any jet or period identity.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Sequence


@dataclass(frozen=True)
class AJRCertificate:
    branch_label: str
    q0: int
    generators: Sequence[str]
    jet_orders: Mapping[str, Sequence[int]]
    horizontal_match_verified: bool
    jet_vanishing_verified: bool
    finite_ledger_verified: bool
    faithful_endpoint: bool
    endpoint_value: str
    finite_place_cost: float
    archimedean_cost: float
    generic_cofactor_line_verified: bool
    contracted_source_primitive_verified: bool
    selected_lift_collision_verified: bool
    other_lifts_height_bound_verified: bool
    contracted_norm_nonzero_verified: bool
    full_circuit_coupling_verified: bool
    etale_or_crystalline_zero_verified: bool
    power_orbit_functorial_verified: bool
    uniform_complexity_in_power_verified: bool
    return_square_verified: bool


def validate(cert: AJRCertificate) -> list[str]:
    errors: list[str] = []
    if not cert.branch_label:
        errors.append("missing branch label")
    if cert.q0 < 0:
        errors.append("q0 must be nonnegative")
    if not cert.generators:
        errors.append("empty relation-generator list")
    for generator in cert.generators:
        orders = set(cert.jet_orders.get(generator, ()))
        missing = [k for k in range(cert.q0 + 1) if k not in orders]
        if missing:
            errors.append(f"{generator}: missing jet orders {missing}")
    if not cert.horizontal_match_verified:
        errors.append("horizontal comparison is unverified")
    if not cert.jet_vanishing_verified:
        errors.append("selected-point jet vanishing is unverified")
    if not cert.finite_ledger_verified:
        errors.append("finite-place/archimedean ledger is unverified")
    if not cert.faithful_endpoint:
        errors.append("endpoint comparison is not marked faithful")
    if not cert.endpoint_value:
        errors.append("missing nonzero endpoint value")
    if cert.finite_place_cost < 0 or cert.archimedean_cost < 0:
        errors.append("place costs must be nonnegative")
    if not cert.generic_cofactor_line_verified:
        errors.append("generic circuit cofactor line is unverified")
    if not cert.contracted_source_primitive_verified:
        errors.append("cofactor-contracted source lattice is not primitive")
    if not cert.selected_lift_collision_verified:
        errors.append("selected etale lift collision order is unverified")
    if not cert.other_lifts_height_bound_verified:
        errors.append("other-lift and conjugate-place height bound is unverified")
    if not cert.contracted_norm_nonzero_verified:
        errors.append("cofactor-contracted norm nonvanishing is unverified")
    if not cert.full_circuit_coupling_verified:
        errors.append("arithmetic object is not coupled to the full circuit")
    if not cert.etale_or_crystalline_zero_verified:
        errors.append("complex vanishing has no etale or crystalline zero certificate")
    if not cert.power_orbit_functorial_verified:
        errors.append("arithmetic realization is not functorial under power maps")
    if not cert.uniform_complexity_in_power_verified:
        errors.append("certificate complexity is not uniform along the power orbit")
    if not cert.return_square_verified:
        errors.append("evaluation return square is unverified")
    return errors


if __name__ == "__main__":
    complete = AJRCertificate(
        branch_label="selected-log-branch",
        q0=2,
        generators=("f1", "f2"),
        jet_orders={"f1": (0, 1, 2), "f2": (0, 1, 2)},
        horizontal_match_verified=True,
        jet_vanishing_verified=True,
        finite_ledger_verified=True,
        faithful_endpoint=True,
        endpoint_value="a_N != 0",
        finite_place_cost=1.25,
        archimedean_cost=0.75,
        generic_cofactor_line_verified=True,
        contracted_source_primitive_verified=True,
        selected_lift_collision_verified=True,
        other_lifts_height_bound_verified=True,
        contracted_norm_nonzero_verified=True,
        full_circuit_coupling_verified=True,
        etale_or_crystalline_zero_verified=True,
        power_orbit_functorial_verified=True,
        uniform_complexity_in_power_verified=True,
        return_square_verified=True,
    )
    incomplete = AJRCertificate(
        branch_label="",
        q0=2,
        generators=("f1",),
        jet_orders={"f1": (0, 2)},
        horizontal_match_verified=False,
        jet_vanishing_verified=False,
        finite_ledger_verified=False,
        faithful_endpoint=False,
        endpoint_value="",
        finite_place_cost=0,
        archimedean_cost=0,
        generic_cofactor_line_verified=False,
        contracted_source_primitive_verified=False,
        selected_lift_collision_verified=False,
        other_lifts_height_bound_verified=False,
        contracted_norm_nonzero_verified=False,
        full_circuit_coupling_verified=False,
        etale_or_crystalline_zero_verified=False,
        power_orbit_functorial_verified=False,
        uniform_complexity_in_power_verified=False,
        return_square_verified=False,
    )
    complex_only = AJRCertificate(
        branch_label="selected-log-branch",
        q0=0,
        generators=("f",),
        jet_orders={"f": (0,)},
        horizontal_match_verified=True,
        jet_vanishing_verified=True,
        finite_ledger_verified=True,
        faithful_endpoint=True,
        endpoint_value="a_N != 0",
        finite_place_cost=0,
        archimedean_cost=0,
        generic_cofactor_line_verified=True,
        contracted_source_primitive_verified=True,
        selected_lift_collision_verified=True,
        other_lifts_height_bound_verified=True,
        contracted_norm_nonzero_verified=True,
        full_circuit_coupling_verified=True,
        etale_or_crystalline_zero_verified=False,
        power_orbit_functorial_verified=True,
        uniform_complexity_in_power_verified=True,
        return_square_verified=True,
    )
    assert validate(complete) == []
    assert len(validate(incomplete)) == 17
    assert validate(complex_only) == [
        "complex vanishing has no etale or crystalline zero certificate"
    ]
    print("complete certificate: accepted")
    print("incomplete certificate errors:", validate(incomplete))
    print("complex-only certificate errors:", validate(complex_only))
