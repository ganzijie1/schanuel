"""Validate the finite Kummer--Galois compatibility interface of Note 723.

This checks the shape of a proposed certificate.  It does not prove
irreducibility, the B_dR Kummer translation formula for a proposed object,
or transfer a complex zero to a finite B_dR truncation.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from sympy import isprime


@dataclass(frozen=True)
class KGCCertificate:
    polynomial_degree: int
    tensor_relation_degree: int
    kummer_prime: int
    binomial_irreducible_verified: bool
    propagated_branch_indices: Sequence[int]
    propagated_relation_verified: Sequence[bool]
    coefficient_field_fixed: bool
    full_circuit_coupling_verified: bool
    bdR_truncation_order: int
    complex_to_truncated_bdR_zero_verified: bool
    filtered_lift_to_full_bdR_verified: bool
    bdR_kummer_translation_verified: bool


def validate(cert: KGCCertificate) -> list[str]:
    errors: list[str] = []
    d = cert.polynomial_degree
    tensor_degree = cert.tensor_relation_degree
    ell = cert.kummer_prime

    if d < 1:
        errors.append("terminal polynomial degree must be positive")
    if tensor_degree < d:
        errors.append("full-circuit tensor degree cannot be below terminal degree")
    if not isprime(ell):
        errors.append("Kummer level must be prime")
    if ell <= d:
        errors.append("Kummer prime must exceed the terminal polynomial degree")
    if not cert.binomial_irreducible_verified:
        errors.append("X^ell-q irreducibility is unverified")

    branches = tuple(cert.propagated_branch_indices)
    if any(k < 0 or k >= ell for k in branches):
        errors.append("branch index lies outside the Kummer packet")
    if len(set(branches)) != len(branches):
        errors.append("propagated branch indices are not distinct")
    if len(branches) < d + 1:
        errors.append(f"need at least {d + 1} propagated branches")
    if len(cert.propagated_relation_verified) != len(branches):
        errors.append("branch and propagated-relation lists have different lengths")
    elif not all(cert.propagated_relation_verified):
        errors.append("the terminal relation is unverified on some branch")

    if not cert.coefficient_field_fixed:
        errors.append("comparison does not fix the terminal polynomial coefficients")
    if not cert.full_circuit_coupling_verified:
        errors.append("Kummer packet is not coupled to the full equality surface")
    if cert.bdR_truncation_order < tensor_degree + 1:
        errors.append(
            f"B_dR truncation order must be at least {tensor_degree + 1}"
        )
    if not cert.complex_to_truncated_bdR_zero_verified:
        errors.append("complex-to-truncated-B_dR zero transfer is unverified")
    if not cert.filtered_lift_to_full_bdR_verified:
        errors.append("filtered lift from truncated to full B_dR vanishing is unverified")
    if not cert.bdR_kummer_translation_verified:
        errors.append("B_dR Kummer translation by the cyclotomic period is unverified")
    return errors


if __name__ == "__main__":
    complete = KGCCertificate(
        polynomial_degree=2,
        tensor_relation_degree=4,
        kummer_prime=5,
        binomial_irreducible_verified=True,
        propagated_branch_indices=(0, 1, 2),
        propagated_relation_verified=(True, True, True),
        coefficient_field_fixed=True,
        full_circuit_coupling_verified=True,
        bdR_truncation_order=5,
        complex_to_truncated_bdR_zero_verified=True,
        filtered_lift_to_full_bdR_verified=True,
        bdR_kummer_translation_verified=True,
    )
    incomplete = KGCCertificate(
        polynomial_degree=3,
        tensor_relation_degree=5,
        kummer_prime=3,
        binomial_irreducible_verified=False,
        propagated_branch_indices=(0, 0),
        propagated_relation_verified=(True, False),
        coefficient_field_fixed=False,
        full_circuit_coupling_verified=False,
        bdR_truncation_order=3,
        complex_to_truncated_bdR_zero_verified=False,
        filtered_lift_to_full_bdR_verified=False,
        bdR_kummer_translation_verified=False,
    )
    assert validate(complete) == []
    assert validate(incomplete)
    print("complete KGC certificate: accepted")
    print("incomplete KGC certificate errors:", validate(incomplete))
