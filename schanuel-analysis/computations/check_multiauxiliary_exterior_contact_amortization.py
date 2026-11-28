"""Exact low-memory checks for multi-auxiliary contact amortization."""

from __future__ import annotations

from fractions import Fraction as Q
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]


def exponent_ledgers() -> None:
    # Standard 13/10 track.
    t0 = Q(6, 5)
    t1 = Q(1, 2)
    kappa = Q(49, 40)
    u = Q(13, 10)
    ell = t0 + t1 - kappa
    contact = Q(1) + ell
    threshold = contact - u
    assert ell == Q(19, 40)
    assert contact == Q(59, 40)
    assert threshold == Q(7, 40) > 0

    # Per-direction repetition: rho cancels identically.
    for rho in (Q(1, 10), Q(1, 5), Q(3, 5)):
        assert (contact + rho) - (u + rho) == threshold

    # CommonRoy 27/20 track.
    t0 = Q(6, 5)
    t1 = Q(3, 5)
    kappa = Q(32, 25)
    u = Q(27, 20)
    ell = t0 + t1 - kappa
    contact = Q(1) + ell
    threshold = contact - u
    assert ell == Q(13, 25)
    assert contact == Q(38, 25)
    assert threshold == Q(17, 100) > 0

    # Feasible shared-cost schedule rho=h=3/5.
    rho = Q(3, 5)
    h = rho
    gain = u + rho
    costs = {
        "shared_contact": contact,
        "coefficient_exterior": Q(1) + rho,
        "per_column_structural": kappa + rho,
        "normal_readout": rho + max(t1, h),
        "hadamard": rho,
    }
    assert gain == Q(39, 20)
    assert costs["shared_contact"] == Q(38, 25)
    assert costs["per_column_structural"] == Q(47, 25)
    assert all(value < gain for value in costs.values())
    assert gain - max(costs.values()) == Q(7, 100)

    # Dimension survival for the principal theta endpoint.
    exceptional = 2 * u - 1
    endpoint_rank = min(t0 + t1, t0 + h)
    h_threshold = exceptional - t0
    assert exceptional == Q(17, 10)
    assert h_threshold == Q(1, 2)
    assert h > h_threshold
    assert endpoint_rank == Q(9, 5) > exceptional
    assert rho < endpoint_rank

    print("standard shared-contact threshold:", Q(7, 40))
    print("CommonRoy shared-contact threshold:", threshold)
    print("CommonRoy gain exponent:", gain)
    for name, value in costs.items():
        print(f"  {name:28s} {value}")


def block_diagonal_counterexample() -> None:
    # One scalar contact block has determinant g(T).  Its r-fold direct sum
    # has determinant g(T)^r, so logarithmic defect is exactly additive.
    T = sp.symbols("T")
    g = (T - 1) * (T + 2)
    scalar_block = sp.diag(g, 1)
    assert sp.factor(scalar_block.det()) == g

    for rank in range(1, 6):
        block = sp.diag(*([scalar_block] * rank))
        assert sp.expand(block.det() - g**rank) == 0
        assert sp.degree(block.det(), T) == rank * sp.degree(g, T)
        assert block.rank() == 2 * rank

    # Independent columns and nonzero top exterior therefore do not imply a
    # once-paid divisor.  This is an exact determinant-line obstruction.
    numeric = scalar_block.subs(T, 3)
    double = sp.diag(numeric, numeric)
    assert double.det() == numeric.det() ** 2 != 0


def status_markers() -> None:
    text = (ROOT / "MULTIAUXILIARY-EXTERIOR-CONTACT-AMORTIZATION-AUDIT.md").read_text(
        encoding="utf-8"
    )
    markers = (
        "RAW_R_FOLD_ANALYTIC_GAIN:                         PROVED",
        "UNIVERSAL_CONTACT_AMORTIZATION_FROM_EXTERIORS:    FALSE",
        "COMMONROY_SHARED_CONTACT_THRESHOLD:               17/100",
        "ACTUAL_T4_PRESCRIBED_LABEL_SURVIVAL:               OPEN",
        "JOINT_ALTERNATING_CONTACT_RETURN:                  OPEN",
        "SAME_OBJECT_ADELIC_PRODUCT_FORMULA:                OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    exponent_ledgers()
    block_diagonal_counterexample()
    status_markers()
    print("PASS: multi-auxiliary exterior contact-amortization audit")


if __name__ == "__main__":
    main()
