"""Exact Smith/Gram/Pluecker checks for the normalized boundary packet."""

from itertools import combinations
from math import gcd, prod
from pathlib import Path

import sympy as sp

from check_t4_derivative_topconormal_multiplicity import derivative_rows
from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    saturated_kernel_rows,
    smith_factors,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-BOUNDARY-ADELIC-COVOLUME-AUDIT.md"


def packet(A, B, T, primes):
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    gamma = sp.Matrix(
        derivative_rows(A, B, T, [p + 1 for p in primes], A + 1)
    ) * sp.Matrix(kernel).T
    moduli = [p ** (T - h) for h in range(A + 1) for p in primes]
    beta = sp.diag(*[sp.Rational(1, modulus) for modulus in moduli]) * gamma
    assert all(value.q == 1 for value in beta)
    return gamma, beta.applyfunc(int), moduli


def maximal_minors(matrix):
    result = {}
    for selected in combinations(range(matrix.rows), matrix.cols):
        result[selected] = int(matrix[list(selected), :].det())
    return result


def check_same_minor_and_gram_identity():
    for A, B, T, primes in (
        (1, 2, 3, [5, 7, 11]),
        (2, 2, 4, [5, 7, 11]),
        (2, 3, 6, [7, 11, 13, 17]),
    ):
        gamma, beta, moduli = packet(A, B, T, primes)
        gamma_minors = maximal_minors(gamma)
        beta_minors = maximal_minors(beta)
        for selected, determinant in gamma_minors.items():
            labelled_factor = prod(moduli[row] for row in selected)
            assert determinant == labelled_factor * beta_minors[selected]
        assert int((gamma.T * gamma).det()) == sum(value * value for value in gamma_minors.values())
        assert int((beta.T * beta).det()) == sum(value * value for value in beta_minors.values())
        assert int((gamma.T * gamma).det()) == sum(
            prod(moduli[row] for row in selected) ** 2 * determinant**2
            for selected, determinant in beta_minors.items()
        )


def check_exact_normalized_lattice_data():
    expected = {
        (1, 2, 3): ([1, 2, 4], 8, 1857792),
        (2, 2, 4): ([1, 2, 4, 4, 8], 256, 1900285475535074099200),
        (2, 3, 6): ([1, 2, 2, 4, 48, 864], 663552,
                    9466764641896371642229053787331672001303492603936768),
    }
    prime_sets = {
        (1, 2, 3): [5, 7, 11],
        (2, 2, 4): [5, 7, 11],
        (2, 3, 6): [7, 11, 13, 17],
    }
    for key, (factors_expected, content_expected, gram_expected) in expected.items():
        A, B, T = key
        _gamma, beta, _moduli = packet(A, B, T, prime_sets[key])
        factors = smith_factors([[int(x) for x in row] for row in beta.tolist()])
        minors = [abs(value) for value in maximal_minors(beta).values() if value]
        assert factors == factors_expected
        assert gcd(*minors) == content_expected == prod(factors)
        assert int((beta.T * beta).det()) == gram_expected
        assert gcd(content_expected, prod(prime_sets[key])) == 1


def check_source_unimodular_invariance():
    gamma, beta, moduli = packet(1, 2, 3, [5, 7, 11])
    V = sp.eye(beta.cols)
    V[0, 1] = 3
    V[2, 0] = -2
    assert abs(int(V.det())) == 1
    old = maximal_minors(beta)
    new = maximal_minors(beta * V)
    assert all(new[key] == int(V.det()) * old[key] for key in old)
    assert gamma * V == sp.diag(*moduli) * beta * V


def check_tautological_inverse_metric_cancellation():
    for beta, source_gram in (
        (sp.Matrix([[2, 1], [1, 1]]), sp.diag(3, 5)),
        (sp.Matrix([[3, 1, 0], [1, 2, 1], [0, 1, 2]]), sp.diag(2, 5, 7)),
    ):
        inverse = beta.inv()
        target_gram = inverse.T * source_gram * inverse
        assert beta.T * target_gram * beta == source_gram
        assert sp.cancel(target_gram.det() - source_gram.det() / beta.det() ** 2) == 0


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "SAME_MINOR_LABELLED_FACTOR:                       EXACT",
        "GRAM_CAUCHY_BINET_LEDGER:                         EXACT",
        "PURE_LATTICE_SUBCRITICAL_INDEX_TRANSFORM:         IMPOSSIBLE",
        "NORMALIZED_PACKET_SELECTED_PRIME_CONTENT:         ABSENT_IN_SAMPLES",
        "ROY_ANALYTIC_PAIRING_GAIN:                        OPEN",
        "TAUTOLOGICAL_BETA_INVERSE_METRIC_GAIN:            EXACTLY_CANCELLED",
        "SCHANUEL_PROVED:                                  FALSE",
        "det(Gamma^T Gamma)",
        "[1,2,4]",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_same_minor_and_gram_identity()
    check_exact_normalized_lattice_data()
    check_source_unimodular_invariance()
    check_tautological_inverse_metric_cancellation()
    check_report_contract()
    print("BOUNDARY_ADELIC_COVOLUME_AUDIT=PASS")
    print("PURE_LATTICE_SUBCRITICAL_INDEX_TRANSFORM=IMPOSSIBLE")
    print("ROY_ANALYTIC_PAIRING_GAIN=OPEN")
    print("TAUTOLOGICAL_BETA_INVERSE_METRIC_GAIN=EXACTLY_CANCELLED")
    print("SCHANUEL_PROVED=FALSE")
