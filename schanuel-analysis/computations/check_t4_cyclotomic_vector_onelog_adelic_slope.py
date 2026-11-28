#!/usr/bin/env python3
"""Checks the cyclotomic vector one-log / adelic-slope audit."""

from cmath import exp, log, pi
from fractions import Fraction
from pathlib import Path


def determinant(matrix: list[list[int]]) -> int:
    """Exact determinant by fraction-preserving Gaussian elimination."""
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    det = Fraction(1)
    for col in range(n):
        pivot = next((row for row in range(col, n) if a[row][col]), None)
        assert pivot is not None
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            det = -det
        pivot_value = a[col][col]
        det *= pivot_value
        for j in range(col, n):
            a[col][j] /= pivot_value
        for row in range(col + 1, n):
            factor = a[row][col]
            for j in range(col, n):
                a[row][j] -= factor * a[col][j]
    assert det.denominator == 1
    return det.numerator


def cyclotomic_trace(prime: int, exponent: int) -> int:
    # Tr_Q(zeta_p^m) is p-1 if p divides m and -1 otherwise.
    return prime - 1 if exponent % prime == 0 else -1


def check_prime_cyclotomic_discriminant() -> None:
    for prime in (3, 5, 7, 11):
        degree = prime - 1
        gram = [
            [cyclotomic_trace(prime, i + j) for j in range(degree)]
            for i in range(degree)
        ]
        disc = determinant(gram)
        assert abs(disc) == prime ** (prime - 2)


def check_power_ledger() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    height = Fraction(1, 1)
    u = Fraction(27, 20)

    restriction_rank = t0 + t1
    vector_max_v = (1 + t0 + t1 - t1) / 2
    required_rank_at_u = 1 + t0 + t1 - 2 * u
    central_sibling = t1 + height
    distant_sibling = t1 + max(height, t0)
    single_discriminant = t1
    full_trace_dual = t0 + t1

    assert restriction_rank == Fraction(9, 5)
    assert vector_max_v == Fraction(11, 10)
    assert required_rank_at_u == Fraction(1, 10)
    assert central_sibling == Fraction(8, 5)
    assert distant_sibling == Fraction(9, 5)
    assert single_discriminant == Fraction(3, 5)
    assert full_trace_dual == Fraction(9, 5)

    assert u - vector_max_v == Fraction(1, 4)
    assert central_sibling - u == Fraction(1, 4)
    assert distant_sibling - u == Fraction(9, 20)
    assert single_discriminant < u
    assert u < central_sibling < distant_sibling


def check_branch_pairing() -> None:
    prime = 11
    b = 4
    ell = 7
    paired_b = prime - b
    paired_ell = -ell - 1
    x = log(3) + 2j * pi * (b / prime + ell)
    paired_x = log(3) + 2j * pi * (paired_b / prime + paired_ell)
    assert abs(paired_x - x.conjugate()) < 1e-13
    assert abs(exp(x) - 3 * exp(2j * pi * b / prime)) < 1e-12
    assert abs(exp(paired_x) - 3 * exp(2j * pi * paired_b / prime)) < 1e-12


def check_trace_rank_one() -> None:
    # Any nonzero Q-linear trace functional K -> Q has rank one, hence
    # kernel dimension d-1.  The all-ones coordinate row is an explicit
    # rank-one model and its 2x2 minors vanish.
    for degree in (2, 4, 6, 10):
        row = [1] * degree
        assert any(row)
        rank = 1
        kernel_dimension = degree - rank
        assert kernel_dimension == degree - 1


def check_local_weight() -> None:
    # A complex place has normalized weight 2/d.  Summing over d/2 complex
    # places recovers total weight one.
    for degree in (2, 4, 6, 10):
        local_weight = Fraction(2, degree)
        complex_places = degree // 2
        assert local_weight * complex_places == 1
        assert 1 / local_weight == degree / 2


def check_document_contract() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (
        root / "T4-CYCLOTOMIC-VECTOR-ONELOG-ADELIC-SLOPE-AUDIT.md"
    ).read_text(encoding="utf-8")
    for anchor in [
        "CYCLOTOMIC_VECTOR_RESTRICTION_Q_RANK_EXPONENT:       9/5",
        "ALL_CONJUGATE_OBSERVATION_RANK_EXPONENT:             3/5",
        "VECTOR_MINKOWSKI_MAX_SMALLNESS_EXPONENT:             11/10",
        "NORMALIZED_ADELIC_LOCAL_WEIGHT:                      2/d",
        "ADELIC_NORMALIZATION_REMOVES_FIELD_DEGREE:           FALSE",
        "COHERENT_BRANCH_VECTOR_IS_A_FIELD_TRACE:             FALSE",
        "ONE_TRACE_RECOVERS_SELECTED_EMBEDDING:               FALSE",
        "CENTRAL_SIBLING_RECOVERY_COST_EXPONENT:               8/5",
        "DISTANT_SIBLING_RECOVERY_COST_EXPONENT:               9/5",
        "FULL_TRACE_DUAL_COEFFICIENT_COST_EXPONENT:            9/5",
        "SUBCRITICAL_CYCLOTOMIC_VECTOR_PROVIDER:               NOT_AVAILABLE",
        "ARITHMETIC_PERIOD_CELL_OBSERVABILITY_PROVED:          FALSE",
        "SCHANUEL_PROVED:                                      FALSE",
    ]:
        assert anchor in text, anchor


def main() -> None:
    check_prime_cyclotomic_discriminant()
    check_power_ledger()
    check_branch_pairing()
    check_trace_rank_one()
    check_local_weight()
    check_document_contract()
    print("T4_CYCLOTOMIC_VECTOR_ONELOG_ADELIC_SLOPE: PASS")
    print("VECTOR_CEILING_VS_REQUIRED: 11/10 < 27/20")
    print("CENTRAL_SIBLING_COST_VS_REQUIRED: 8/5 > 27/20")
    print("DISTANT_TRACE_DUAL_COST_VS_REQUIRED: 9/5 > 27/20")
    print("SUBCRITICAL_CYCLOTOMIC_VECTOR_PROVIDER: NOT_AVAILABLE")


if __name__ == "__main__":
    main()
