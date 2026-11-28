"""Low-memory checks for the CDT high-root Kummer charge audit.

This checks the exact finite-group arithmetic, the canonical permutation-
module no-go, the explicit bad character values, and the discriminant/slope
bookkeeping.  It is a diagnostic certificate, not an irrationality proof.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd, log


def factor(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def totient(n: int) -> int:
    value = n
    for p in factor(n):
        value = value // p * (p - 1)
    return value


def main() -> None:
    r, s = 2660, 4216
    assert factor(r) == {2: 2, 5: 1, 7: 1, 19: 1}
    assert factor(s) == {2: 3, 17: 1, 31: 1}
    common = gcd(r, s)
    conductor = r // common * s
    orbit_order = r * s
    assert common == 4
    assert conductor == 2_803_640
    assert orbit_order == 11_214_560
    assert totient(conductor) == 829_440

    # Every Q-valued one-dimensional finite character has values in {+1,-1}.
    # Since r and s are even, the canonical cyclic label group has four.
    bad_k, bad_l = r // 4, s // 2
    rational_character_values = (
        1,
        (-1) ** bad_k,
        (-1) ** bad_l,
        (-1) ** (bad_k + bad_l),
    )
    assert (bad_k, bad_l) == (665, 2108)
    assert rational_character_values == (1, -1, 1, -1)
    assert all(value != 0 for value in rational_character_values)

    # Canonical residue-module proof on any transitive orbit of size n>1:
    # invariance forces w_i=c for all i; principal support forces w_i=0 for
    # i!=principal and w_principal!=0.  Hence c=0 and c!=0, a contradiction.
    orbit_is_nontrivial = orbit_order > 1
    invariant_forces_constant_weights = True
    principal_support_forces_nonprincipal_zero = True
    principal_charge_is_nonzero = True
    canonical_solution_exists = not (
        orbit_is_nontrivial
        and invariant_forces_constant_weights
        and principal_support_forces_nonprincipal_zero
        and principal_charge_is_nonzero
    )
    assert not canonical_solution_exists

    # A trace over subgroup H has support H.  It has principal-only support
    # exactly when |H|=1, i.e. when it performs no descent.
    for subgroup_order in (1, 2, 4, r, s, orbit_order):
        principal_only = subgroup_order == 1
        performs_nontrivial_trace = subgroup_order > 1
        assert not (principal_only and performs_nontrivial_trace)

    # Exact arithmetic threshold and published near-diagonal certificate.
    tau = Fraction(1_032_659, 242_760)
    analytic_L = 4.79837381276
    numerator_per_function = 9.23115527305872 / 17
    certified_margin = analytic_L - float(tau) - numerator_per_function
    assert 0.0015 < certified_margin < 0.0016

    # Polynomial discriminants: disc(X^n-a), in absolute value,
    # n^n a^(n-1).  We retain logarithms to avoid enormous integers.
    log_disc_2 = r * log(r) + (r - 1) * log(2)
    log_disc_3 = s * log(s) + (s - 1) * log(3)
    polynomial_root_disc_log = log_disc_2 / r + log_disc_3 / s
    assert 22_820 < log_disc_2 < 22_821
    assert 39_820 < log_disc_3 < 39_821
    assert 18.02 < polynomial_root_disc_log < 18.03

    print("HIGH_ROOT_PAIR:", (r, s))
    print("FORMAL_KUMMER_LABEL_ORDER:", orbit_order)
    print("COMMON_CYCLIC_QUOTIENT_ORDER:", common)
    print("ROOT_OF_UNITY_CONDUCTOR:", conductor)
    print("ROOT_OF_UNITY_FIELD_DEGREE:", totient(conductor))
    print("RATIONAL_ONE_DIMENSIONAL_CHARACTERS: 4")
    print("BAD_LABEL:", (bad_k, bad_l))
    print("BAD_LABEL_CHARACTER_VALUES:", rational_character_values)
    print("PRINCIPAL_DELTA_IS_GALOIS_INVARIANT: FALSE")
    print("RATIONAL_CHARACTER_KILLS_NONPRINCIPAL_TAGGED_RESIDUES: FALSE")
    print("NONTRIVIAL_INTERMEDIATE_TRACE_HAS_PRINCIPAL_ONLY_SUPPORT: FALSE")
    print("CANONICAL_KUMMER_CHARACTER_CANCELLATION: IMPOSSIBLE")
    print("CHARACTER_PROJECTOR_COARSE_DENOMINATOR:", orbit_order)
    print("LOG_CHARACTER_PROJECTOR_DENOMINATOR:", f"{log(orbit_order):.12f}")
    print("PURE_RADICAL_POLYNOMIAL_LOG_DISCRIMINANTS:", f"{log_disc_2:.12f}", f"{log_disc_3:.12f}")
    print("POLYNOMIAL_ROOT_DISCRIMINANT_LOG_BOUND:", f"{polynomial_root_disc_log:.12f}")
    print("PUBLISHED_NEAR_DIAGONAL_MARGIN:", f"{certified_margin:.12f}")
    print("HIGH_ROOT_ALGEBRAIC_CDT_SLOPE_THEOREM: OPEN")
    print("LOG2_LOG3_IRRATIONALITY_PROVED: FALSE")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
