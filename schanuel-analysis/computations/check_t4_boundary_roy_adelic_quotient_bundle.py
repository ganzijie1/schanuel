"""Exact checks for the intrinsic boundary adelic quotient bundle.

The construction is deliberately independent of an inverse selected minor.
It uses only the clean subspace, the labelled local diagonal factors, and the
ambient quotient Euclidean metric.
"""

from itertools import combinations
from math import gcd, log
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_cross_h_boundary_cancellation import split_evaluation_matrices
from check_t4_derivative_conormal_exterior_content import (
    analytic_quotient_series,
    quotient_polynomial,
)
from check_t4_growing_level_top_smith_rankone import origin_matrix, saturated_kernel_rows


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-BOUNDARY-ROY-ADELIC-QUOTIENT-BUNDLE-AUDIT.md"


def valuation(value, prime):
    value = sp.Rational(value)

    def integer_valuation(number):
        number = abs(int(number))
        if number == 0:
            return sp.oo
        result = 0
        while number % prime == 0:
            number //= prime
            result += 1
        return result

    return integer_valuation(value.p) - integer_valuation(value.q)


def selected_minor(A, B, T, nodes):
    clean, boundary = split_evaluation_matrices(A, B, T, nodes)
    beta = clean + boundary
    source_rank = beta.cols
    labels = [(h, node) for h in range(A + 1) for node in nodes]
    order = sorted(
        range(beta.rows),
        key=lambda row: ((T - labels[row][0]) * log(labels[row][1]), -row),
        reverse=True,
    )
    selected = []
    current = sp.zeros(0, source_rank)
    for row in order:
        candidate = current.col_join(beta[row, :])
        if candidate.rank() > current.rank():
            selected.append(row)
            current = candidate
        if len(selected) == source_rank:
            break
    assert current.det() != 0
    return (
        clean[selected, :],
        boundary[selected, :],
        current,
        [labels[row] for row in selected],
    )


def annihilator(clean):
    vectors = clean.T.nullspace()
    assert vectors
    result = sp.Matrix.hstack(*vectors).T
    assert result * clean == sp.zeros(result.rows, clean.cols)
    return result


def common_denominator(matrix):
    result = 1
    for value in matrix:
        denominator = int(sp.denom(value))
        result = result * denominator // gcd(result, denominator)
    return result


def projected_local_index(quotient, labels, prime, T):
    """Return [Z M_p^-1 Z_p^r : Z Z_p^r] as a p-adic length."""

    dimension = quotient.rows
    base_valuations = []
    enlarged_valuations = []
    for columns in combinations(range(quotient.cols), dimension):
        determinant = quotient[:, list(columns)].det()
        if determinant == 0:
            continue
        base = valuation(determinant, prime)
        exponent = sum(T - labels[column][0] for column in columns if labels[column][1] == prime)
        base_valuations.append(base)
        enlarged_valuations.append(base - exponent)
    assert base_valuations
    length = min(base_valuations) - min(enlarged_valuations)
    assert length >= 0
    return int(length)


def quotient_metric(quotient):
    gram = (quotient * quotient.T).inv()
    assert gram == gram.T
    assert all(minor.det() > 0 for minor in (gram[:k, :k] for k in range(1, gram.rows + 1)))
    return gram


def complement_rows(quotient):
    rows = [quotient[row, :] for row in range(quotient.rows)]
    rank = quotient.rank()
    complement = []
    for index in range(quotient.cols):
        row = sp.zeros(1, quotient.cols)
        row[0, index] = 1
        candidate = sp.Matrix.vstack(*(rows + complement + [row]))
        if candidate.rank() > rank + len(complement):
            complement.append(row)
        if rank + len(complement) == quotient.cols:
            break
    return sp.Matrix.vstack(*complement) if complement else sp.zeros(0, quotient.cols)


def check_intrinsic_adelic_quotient():
    samples = (
        (1, 2, 3, [5, 7, 11]),
        (2, 2, 4, [5, 7, 11]),
        (2, 3, 6, [7, 11, 13, 17]),
        (3, 3, 7, [11, 13, 17, 19]),
        (3, 4, 8, [11, 13, 17, 19, 23]),
    )
    summaries = []
    total_descent_failures = 0
    for A, B, T, nodes in samples:
        clean, boundary, beta, labels = selected_minor(A, B, T, nodes)
        clearing = common_denominator(beta)
        integral_beta = clearing * beta
        assert all(sp.denom(value) == 1 for value in integral_beta)
        clean_rank = clean.rank()
        quotient = annihilator(clean)
        dimension = quotient.rows

        assert clean_rank <= A
        assert dimension == beta.rows - clean_rank
        assert dimension >= beta.rows - A
        assert quotient * beta == quotient * boundary
        theta = quotient * integral_beta
        assert theta.rank() == dimension
        # Every theta column is literally the image under Z of an integral
        # ambient vector.  This is membership in Z Z_p^r, without assuming
        # that a chosen rational quotient basis is saturated.
        for column in range(integral_beta.cols):
            assert theta[:, column] == quotient * integral_beta[:, column]

        # This is the Euclidean quotient metric induced from Q^r/C.  It is
        # defined from C alone, not by transporting a desired norm through
        # beta^{-1}.
        metric = quotient_metric(quotient)
        projector = quotient.T * metric * quotient
        assert projector * projector == projector
        assert projector * clean == sp.zeros(projector.rows, clean.cols)
        assert projector.rank() == dimension

        local_lengths = {
            prime: projected_local_index(quotient, labels, prime, T)
            for prime in sorted({node for _h, node in labels})
        }
        assert any(length > 0 for length in local_lengths.values())

        # The labelled diagonal does not normally act on Q^r/C.  The local
        # lattice pi(M_p^-1 Z_p^r), rather than a descended endomorphism, is
        # therefore the well-typed finite-place object.
        failures = 0
        for prime in local_lengths:
            diagonal = sp.diag(
                *[
                    prime ** (T - h) if node == prime else 1
                    for h, node in labels
                ]
            )
            if clean.row_join(diagonal * clean).rank() > clean_rank:
                failures += 1
        total_descent_failures += failures

        # Appending an independently weighted quotient norm has the exact
        # determinant cost t^(2d).  This is the finite-dimensional form of
        # the successive-minima/adelic-slope charge.
        complement = complement_rows(quotient)
        split = complement.col_join(quotient)
        assert split.det() != 0
        gram_one = split.T * split
        for weight in (2, 3):
            diagonal_metric = sp.diag(
                *([1] * complement.rows + [weight**2] * dimension)
            )
            weighted = split.T * diagonal_metric * split
            assert sp.factor(weighted.det() / gram_one.det()) == weight ** (2 * dimension)

        summaries.append(
            (A, B, T, beta.rows, clean_rank, dimension, clearing, local_lengths)
        )
    # The smallest rank-one clean sample happens to be coordinate-supported,
    # but already the next sample and every larger sample above fails.
    assert total_descent_failures > 0
    return summaries


def eisenstein_multiplication_matrix(degree, prime, scale):
    """Multiplication by alpha in 1,alpha,... for the proposed polynomial."""

    matrix = sp.zeros(degree)
    for column in range(degree - 1):
        matrix[column + 1, column] = 1
    matrix[0, degree - 1] = (-1) ** (degree + 1) * prime
    matrix[degree - 1, degree - 1] = prime * scale ** (degree - 1)
    return matrix


def check_eisenstein_pisot_candidate():
    # Since p is a unit times alpha^d in the local order, alpha^n has the
    # balanced Smith spectrum q (d-s times), q+1 (s times), n=qd+s.
    for degree, prime, scale in ((3, 5, 2), (4, 5, 2), (5, 7, 3), (6, 5, 2)):
        assert scale % prime != 0
        multiplication = eisenstein_multiplication_matrix(degree, prime, scale)
        assert abs(int(multiplication.det())) == prime
        for exponent in range(1, 2 * degree + 2):
            smith = smith_normal_form(multiplication**exponent, domain=ZZ)
            factors = sorted(abs(int(smith[index, index])) for index in range(degree))
            quotient, remainder = divmod(exponent, degree)
            expected = sorted(
                [prime**quotient] * (degree - remainder)
                + [prime ** (quotient + 1)] * remainder
            )
            assert factors == expected
            assert sp.prod(factors) == prime**exponent

    # Small conjugates do not make the normalized h=0 truncation boundary
    # vanish: its constant term is generically already nonzero.
    for A, B, T in ((1, 2, 3), (2, 2, 4), (2, 3, 6)):
        kernel = saturated_kernel_rows(origin_matrix(A, B, T))
        nonzero_constants = 0
        for vector in kernel:
            quotient = quotient_polynomial(vector, A, B, T, 0)
            analytic = analytic_quotient_series(vector, A, B, T, 0)
            X = quotient.gens[0]
            constant = sp.Poly(quotient - analytic, X).coeff_monomial(1)
            nonzero_constants += int(constant != 0)
        assert nonzero_constants > 0


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "INTRINSIC_BOUNDARY_ADELIC_BUNDLE:                 CONSTRUCTED",
        "BOUNDARY_RANK_ON_SAME_OBJECT:                     AT_LEAST_R_MINUS_A",
        "FINITE_LOCAL_LATTICE_FORMULA:                     EXACT_TROPICAL_PLUCKER",
        "INTEGRAL_PACKET_CLEARING_CHARGED_SEPARATELY:      TRUE",
        "LABELLED_DIAGONAL_DESCENDS_TO_FIXED_QUOTIENT:     FALSE_IN_GENERAL",
        "INDEPENDENT_QUOTIENT_WEIGHT_DETERMINANT_COST:     T_POWER_2D",
        "ROY_ARCHIMEDEAN_SMALLNESS_ON_BOUNDARY_QUOTIENT:   OPEN",
        "EISENSTEIN_PISOT_LARGE_EMBEDDING_RATIONAL_LINE:   FALSE",
        "EISENSTEIN_ALPHA_POWER_SMITH_SPECTRUM:            BALANCED_TOTAL_EXPONENT_N",
        "SMALL_CONJUGATES_FORCE_H0_BOUNDARY_SMALL:         FALSE_IN_GENERAL",
        "SCHANUEL_PROVED:                                  FALSE",
        "pi_I(M_(I,p)^(-1) Z_p^r)",
    )
    for marker in markers:
        assert marker in text, marker


if __name__ == "__main__":
    summaries = check_intrinsic_adelic_quotient()
    check_eisenstein_pisot_candidate()
    check_report_contract()
    print("BOUNDARY_ROY_ADELIC_QUOTIENT_BUNDLE=PASS")
    for summary in summaries:
        print(summary)
    print("ROY_ARCHIMEDEAN_SMALLNESS_ON_BOUNDARY_QUOTIENT=OPEN")
    print("SCHANUEL_PROVED=FALSE")
