#!/usr/bin/env python3
"""Exact low-memory checks for restricted multi-auxiliary Roy survival."""

from __future__ import annotations

from math import comb, factorial, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "RESTRICTED-MULTIAUXILIARY-ROY-SURVIVAL-AUDIT.md"


def falling(i: int, r: int) -> int:
    if r < 0 or r > i:
        return 0
    return factorial(i) // factorial(i - r)


def jet_matrix(A: int, B: int, c: int) -> sp.Matrix:
    rows = [(k, d) for k in range(B + 1) for d in range(A + 1)]
    cols = [(j, i) for j in range(B + 1) for i in range(A + 1)]
    out = sp.zeros(len(rows), len(cols))
    for rr, (k, d) in enumerate(rows):
        for cc, (j, i) in enumerate(cols):
            r = i - d
            if 0 <= r <= min(i, k):
                jpow = 1 if k == r else j ** (k - r)
                out[rr, cc] = c**j * comb(k, r) * falling(i, r) * jpow
    return out


def derivative_matrix(A: int) -> sp.Matrix:
    D = sp.zeros(A + 1)
    for i in range(1, A + 1):
        D[i - 1, i] = i
    return D


def block_factorization(A: int, B: int, c: int) -> sp.Matrix:
    n = A + 1
    D = derivative_matrix(A)
    identity = sp.eye(n)

    L = sp.zeros((B + 1) * n)
    V = sp.zeros((B + 1) * n)
    C = sp.zeros((B + 1) * n)
    for k in range(B + 1):
        for h in range(k + 1):
            block = comb(k, h) * (D ** (k - h))
            L[k * n : (k + 1) * n, h * n : (h + 1) * n] = block
        for j in range(B + 1):
            V[h_slice(h= k, n=n), h_slice(h=j, n=n)] = (j**k) * identity
            if k == j:
                C[k * n : (k + 1) * n, k * n : (k + 1) * n] = c**k * identity
    return L * V * C


def h_slice(h: int, n: int) -> slice:
    return slice(h * n, (h + 1) * n)


def ilcm(values) -> int:
    ans = 1
    for value in values:
        ans = ans * value // gcd(ans, value)
    return ans


def expected_det(A: int, B: int, c: int) -> int:
    vandermonde = 1
    for j in range(1, B + 1):
        vandermonde *= factorial(j)
    scalar = c ** (B * (B + 1) // 2) * vandermonde
    return scalar ** (A + 1)


def check_exact_blocks() -> None:
    for A in range(4):
        for B in range(4):
            c = 3
            J = jet_matrix(A, B, c)
            assert J == block_factorization(A, B, c)
            assert J.det() == expected_det(A, B, c)
            assert J.rank() == (A + 1) * (B + 1)

            inverse = J.inv()
            denominator = ilcm(int(x.q) for x in inverse)
            assert (c**B * factorial(B)) % denominator == 0

            # The exact inverse recovers several deterministic coefficient vectors.
            L = J.cols
            for shift in range(min(3, L)):
                x = sp.Matrix([((q + 1) * (shift + 2)) % 7 - 3 for q in range(L)])
                assert inverse * (J * x) == x


def check_restricted_survival_and_boundary() -> None:
    J = jet_matrix(2, 2, 3)
    X = sp.Matrix.hstack(
        sp.Matrix([1, 0, 1, 0, 0, 0, 0, 0, 0]),
        sp.Matrix([0, 1, 0, 1, 0, 0, 0, 0, 0]),
        sp.Matrix([0, 0, 0, 0, 1, 1, 0, 0, 1]),
    )
    assert X.rank() == 3
    assert (J * X).rank() == 3

    # Injectivity before a consumer does not make a rank-growing scalar consumer.
    identity = sp.eye(2)
    scalar_row = sp.Matrix([[1, 0]])
    assert identity.rank() == 2
    assert (scalar_row * identity).rank() == 1

    # For G=2U-V, V^i maps to 2^i U^i: exact section index.
    for A in range(1, 7):
        section = sp.diag(*[2**i for i in range(A + 1)])
        assert abs(int(section.det())) == 2 ** (A * (A + 1) // 2)


def check_principal_thickening_rank() -> None:
    # The first H jet rows have rank H(A+1); the block minor is exact.
    for A in range(4):
        for B in range(4):
            full = jet_matrix(A, B, 3)
            n = A + 1
            for H in range(1, B + 2):
                prefix = full[: H * n, :]
                assert prefix.rank() == H * n
                first_modes = prefix[:, : H * n]
                expected = (
                    3 ** (H * (H - 1) // 2)
                    * sp.prod(factorial(j) for j in range(1, H))
                ) ** n
                assert first_modes.det() == expected

    # Cumulative Hilbert rank of Q[U,V]/(f^H), deg(f)=d.
    def ambient(T: int) -> int:
        return (T + 1) * (T + 2) // 2 if T >= 0 else 0

    for d in range(1, 4):
        for H in range(1, 5):
            for T in range(H * d, H * d + 6):
                thick = ambient(T) - ambient(T - H * d)
                shifted_layers = sum(
                    ambient(T - h * d) - ambient(T - (h + 1) * d)
                    for h in range(H)
                )
                assert thick == shifted_layers


def check_parameter_budget() -> None:
    # Exact fractions: s0+s1 > t0+t1 and rho+t1 < u.
    t0 = sp.Rational(6, 5)
    t1 = sp.Rational(3, 5)
    s0 = sp.Rational(32, 25)
    s1 = sp.Rational(33, 50)
    rho = sp.Rational(33, 50)
    u = sp.Rational(27, 20)
    assert s0 + s1 == sp.Rational(97, 50)
    assert t0 + t1 == sp.Rational(9, 5)
    assert s0 + s1 > t0 + t1
    assert rho + t1 == sp.Rational(63, 50)
    assert rho + t1 < u


def check_report_anchors() -> None:
    text = REPORT.read_text(encoding="utf-8")
    anchors = [
        "COEFFICIENT_JET_RESTRICTED_SURVIVAL: PROVED",
        "RAW_ANALYTIC_ROY_RESTRICTED_SURVIVAL: PROVED",
        "ACTUAL_T4_TOTALIZATION_RESTRICTED_SURVIVAL: OPEN",
        "ACTUAL_WEIGHTED_SMALL_SINGULAR_VALUE: OPEN",
        "INTEGER_ALTERNATING_RETURN: OPEN",
        "PRINCIPAL_THICKENED_SYMBOL_RANK: PROVED",
        "PRINCIPAL_THICKENED_ACTUAL_FOUR_FACE_REALIZATION: OPEN",
        "GRADED_ALTERNATING_ROY_CONSUMER: OPEN",
        "GATE_I: OPEN",
        "SCHANUEL_PROVED: FALSE",
        "TotalizedRestrictedRoySurvival",
        "rank_Q Theta_H=H(A+1)",
    ]
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_exact_blocks()
    check_restricted_survival_and_boundary()
    check_principal_thickening_rank()
    check_parameter_budget()
    check_report_anchors()
    print("exact_operator_vandermonde_blocks=True")
    print("inverse_denominator_divides_c_power_times_factorial=True")
    print("coefficient_jet_restricted_survival=True")
    print("raw_analytic_ect_survival=THEOREM_ANCHOR")
    print("principal_thickened_symbol_rank=True")
    print("principal_thickened_shifted_hilbert_sum=True")
    print("later_scalar_contraction_can_drop_rank=True")
    print("actual_t4_totalization_survival=OPEN")
    print("RESTRICTED_MULTIAUXILIARY_ROY_SURVIVAL_AUDIT: PASS")


if __name__ == "__main__":
    main()
