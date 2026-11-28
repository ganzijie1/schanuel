"""Exact checks for the matrix-channel coupling denominator audit."""

from __future__ import annotations

from itertools import combinations
from math import factorial, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MATRIX-CHANNEL-COUPLING-DENOMINATOR-AUDIT.md"


def jet_matrix(m: int, w: int, t: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                0 if h < i else factorial(h) // factorial(h - i) * b ** (h - i)
                for b in range(w)
                for i in range(m)
            ]
            for h in range(t)
        ]
    )


def delta_matrix(m: int, w: int) -> sp.Matrix:
    result = sp.zeros(m * w, m * w)
    for b in range(w):
        for i in range(m):
            if i:
                result[b * m + i - 1, b * m + i] += i
            result[b * m + i, b * m + i] += b
    return result


def multiplier_matrix(r: int, source_m: int, source_w: int) -> sp.Matrix:
    target_m = source_m + r - 1
    target_w = source_w + 1
    result = sp.zeros(target_m * target_w, source_m * source_w)
    for b in range(source_w):
        for i in range(source_m):
            source = b * source_m + i
            result[(b + 1) * target_m + i, source] += 1
            for j in range(r):
                result[b * target_m + i + j, source] -= sp.Rational(1, factorial(j))
    return result


def operator_matrix(r: int, source_m: int, source_w: int) -> sp.Matrix:
    return multiplier_matrix(r, source_m, source_w) * delta_matrix(source_m, source_w) ** r


def primitive_circuit(matrix: sp.Matrix, basis: tuple[int, ...], e: int) -> sp.Matrix:
    columns = list(basis) + [e]
    sub = matrix[:, columns]
    cofactors = [(-1) ** j * int(sub[:, [k for k in range(len(columns)) if k != j]].det()) for j in range(len(columns))]
    content = gcd(*[abs(value) for value in cofactors])
    result = sp.zeros(matrix.cols, 1)
    for column, value in zip(columns, cofactors):
        result[column] = value // content
    assert matrix * result == sp.zeros(matrix.rows, 1)
    return result


def vp(value: int, p: int) -> int:
    value = abs(value)
    if value == 0:
        return 10**9
    answer = 0
    while value % p == 0:
        value //= p
        answer += 1
    return answer


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "TRUNCATED_EXPONENTIAL_MULTIPLIER_ORDER_R:            PROVED",
        "O_R_PRESERVES_LITERAL_F_T:                          PROVED",
        "O_R_SPECTRAL_DEGREE:                                1",
        "O_R_LOWERS_R_ADDITIVE_CHANNELS:                     PROVED",
        "O_R_FINITE_BOX_SOURCE:                              F_T(m-r+1,W-1)",
        "M_R_EXACT_COMMON_DENOMINATOR:                       (r-1)!",
        "LITERAL_KERNEL_UNIFORMLY_ABSORBS_FACTORIAL:         FALSE",
        "RESTRICTED_OPERATOR_DENOMINATOR_LOG_LOWER_BOUND:    Theta(r)",
        "SPECTRAL_MONOMIAL_CONTACT_DENOMINATOR_TRADEOFF:     PROVED",
        "SUBCRITICAL_DENOMINATOR_WITH_Q_LE_GLOBAL_WIDTH:     FALSE",
        "ACTIVE_R_EQUALS_N_23_OVER_20_IS_SUBCRITICAL:        FALSE",
        "SPECIAL_CONGRUENCE_SHORT_PACKET_TOEPLITZ_RANK:      OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def check_multiplier_and_denominator() -> None:
    z = sp.symbols("z")
    for r in range(2, 10):
        multiplier = sp.exp(z) - sum(z**j / factorial(j) for j in range(r))
        series = sp.series(multiplier, z, 0, r + 2).removeO().expand()
        assert all(series.coeff(z, j) == 0 for j in range(r))
        assert series.coeff(z, r) == sp.Rational(1, factorial(r))
        coefficients = [sp.Rational(1)] + [sp.Rational(1, factorial(j)) for j in range(r)]
        assert sp.ilcm(*[coefficient.q for coefficient in coefficients]) == factorial(r - 1)


def check_finite_box_action_and_lowering() -> None:
    for r, source_m, source_w, t in ((2, 4, 4, 7), (3, 5, 4, 9), (4, 6, 4, 11)):
        source_j = jet_matrix(source_m, source_w, t)
        target_m = source_m + r - 1
        target_w = source_w + 1
        target_j = jet_matrix(target_m, target_w, t)
        operator = operator_matrix(r, source_m, source_w)
        for vector in source_j.nullspace():
            assert target_j * operator * vector == sp.zeros(t, 1)

        # On Z^k X^b the unique spectral b+1 term contains
        # (k)_r Z^(k-r), proving genuine r-layer lowering.
        k, b = r + 1, 1
        monomial = sp.zeros(source_m * source_w, 1)
        monomial[b * source_m + k] = 1
        image = operator * monomial
        expected = factorial(k) // factorial(k - r)
        assert image[(b + 1) * target_m + k - r] == expected


def minimum_valuation_basis(matrix: sp.Matrix, p: int) -> tuple[int, ...]:
    best = None
    best_value = 10**9
    for columns in combinations(range(matrix.cols), matrix.rows):
        determinant = int(matrix[:, columns].det())
        if determinant:
            value = vp(determinant, p)
            if value < best_value:
                best_value = value
                best = columns
    assert best is not None
    return best


def check_middle_prime_literal_witnesses() -> None:
    # Small exact instances of W<p<r<T and positive source nullity.
    for r, p, source_m, source_w, t in ((5, 3, 4, 2, 6), (7, 5, 5, 2, 8)):
        assert source_w < p < r < t
        assert 2 * p > r
        jets = jet_matrix(source_m, source_w, t)
        basis = minimum_valuation_basis(jets, p)
        positive_nonbasis = [e for e in range(source_m, jets.cols) if e not in basis]
        assert positive_nonbasis
        witness = primitive_circuit(jets, basis, positive_nonbasis[0])
        assert int(witness[positive_nonbasis[0]]) % p != 0

        operator = operator_matrix(r, source_m, source_w)
        denominator = factorial(r - 1)
        numerator_image = (denominator * operator * witness).applyfunc(int)
        assert any(int(value) % p != 0 for value in numerator_image)
        rational_image = operator * witness
        assert any(entry.q % p == 0 for entry in rational_image)


def check_active_scales() -> None:
    r_power = sp.Rational(23, 20)
    m_power = sp.Rational(6, 5)
    local_w_power = sp.Rational(11, 20)
    global_w_power = sp.Rational(3, 5)
    assert local_w_power < global_w_power < 1 < r_power < m_power
    assert r_power > 1  # exp(Omega(r)) is not exp(o(N)).


def check_spectral_degree_denominator_tradeoff() -> None:
    for r in range(5, 14):
        middle_primes = [p for p in list(sp.primerange(r // 2 + 1, r)) if 2 * p > r]
        for q in range(1, 9):
            coefficients = [sp.Rational(q**j, factorial(j)) for j in range(r)]
            denominator = sp.ilcm(*[coefficient.q for coefficient in coefficients])
            for p in middle_primes:
                if q % p:
                    assert denominator % p == 0

            # Taylor coefficients are uniquely forced by order-r contact.
            z = sp.symbols("z")
            contact = sp.exp(q * z) - sum(coefficients[j] * z**j for j in range(r))
            series = sp.series(contact, z, 0, r + 1).removeO().expand()
            assert all(series.coeff(z, j) == 0 for j in range(r))
            assert series.coeff(z, r) == sp.Rational(q**r, factorial(r))


def main() -> None:
    require_markers()
    check_multiplier_and_denominator()
    check_finite_box_action_and_lowering()
    check_middle_prime_literal_witnesses()
    check_active_scales()
    check_spectral_degree_denominator_tradeoff()
    print("PASS: low-spectral matrix coupling and literal factorial denominator barrier")


if __name__ == "__main__":
    main()
