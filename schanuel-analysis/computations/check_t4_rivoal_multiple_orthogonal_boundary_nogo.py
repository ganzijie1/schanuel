"""Exact checks for the Rivoal/multiple-orthogonal boundary transfer audit.

The point of this checker is not to reproduce Rivoal's asymptotic analysis.
It checks the algebraic interfaces that a direct transfer would have to
respect: the actual E_h packet, the fixed quotient metric, the labelled
local lattice, and the moment functionals occurring in the logarithmic
Pade remainder.
"""

from math import factorial, gcd, lcm
from pathlib import Path

import sympy as sp

from check_t4_boundary_roy_adelic_quotient_bundle import (
    annihilator,
    common_denominator,
    projected_local_index,
    quotient_metric,
    selected_minor,
)
from check_t4_derivative_conormal_exterior_content import (
    analytic_quotient_series,
    quotient_polynomial,
)
from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    saturated_kernel_rows,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-RIVOAL-MULTIPLE-ORTHOGONAL-BOUNDARY-NOGO-AUDIT.md"
X = sp.symbols("X")


def boundary_polynomial(vector, A, B, T, h):
    """The actual E_h in Q_h=J_{<h}A_h+X^h E_h."""

    quotient = quotient_polynomial(vector, A, B, T, h)
    return sp.Poly(
        sum(quotient.coeff_monomial(X ** (h + k)) * X**k for k in range(B)),
        X,
    )


def coefficient_matrix(A, B, T, h):
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    return sp.Matrix(
        [
            [boundary_polynomial(vector, A, B, T, h).coeff_monomial(X**k) for vector in kernel]
            for k in range(B)
        ]
    )


def log_pade_Q(poly, z):
    """Q(z)=-int_0^1 (P(z)-P(t))/(z-t) dt, evaluated exactly."""

    if poly.is_zero:
        return sp.Integer(0)
    result = 0
    for degree in range(1, poly.degree() + 1):
        coefficient = poly.coeff_monomial(X**degree)
        result -= coefficient * sum(
            z ** (degree - 1 - power) / sp.Integer(power + 1)
            for power in range(degree)
        )
    return sp.expand(result)


def lcm_denominators(matrix):
    result = 1
    for value in matrix:
        result = lcm(result, int(sp.denom(value)))
    return result


def check_ordinary_log_remainders():
    # The Taylor identity is certified by its derivative and zero initial
    # value.  After division by X^T, the remainder has a nonzero limit.
    for T in range(1, 10):
        truncation = sum(sp.Rational((-1) ** (k + 1), k) * X**k for k in range(1, T))
        remainder = sp.log(1 + X) - truncation
        derivative = sp.factor(sp.diff(remainder, X))
        expected = sp.factor((-1) ** (T - 1) * X ** (T - 1) / (1 + X))
        assert sp.simplify(derivative - expected) == 0
        assert remainder.subs(X, 0) == 0
        assert sp.limit(remainder / X**T, X, 0) == sp.Rational((-1) ** (T - 1), T)

    # For P of degree <B, the polynomial part Q has the exact universal
    # clearing lcm(1,...,B-1).  The first n Cauchy moments have universal
    # clearing lcm(1,...,B+n-1).
    for B in range(2, 9):
        q_map = sp.zeros(B, B)
        for degree in range(B):
            basis = sp.Poly(X**degree, X)
            value = log_pade_Q(basis, X)
            for power in range(B):
                q_map[power, degree] = sp.Poly(value, X).coeff_monomial(X**power)
        assert lcm_denominators(q_map) == lcm(*range(1, B))

        for n in range(1, 6):
            moments = sp.Matrix(
                [[sp.Rational(1, degree + k + 1) for degree in range(B)] for k in range(n)]
            )
            assert lcm_denominators(moments) == lcm(*range(1, B + n))


def check_moment_rank_dichotomy():
    # The ordinary logarithmic Pade remainder is small because initial
    # moments vanish.  Fewer than B moments do not determine evaluation at
    # any node p>1; B moments kill the whole polynomial of degree <B.
    for B in range(2, 9):
        hilbert = sp.Matrix(
            [[sp.Rational(1, row + column + 1) for column in range(B)] for row in range(B)]
        )
        assert hilbert.det() != 0
        for n in range(1, B):
            moment_map = hilbert[:n, :]
            assert moment_map.rank() == n
            kernel = moment_map.nullspace()
            assert kernel
            for node in (2, 5, 11):
                evaluation = sp.Matrix([[node**degree for degree in range(B)]])
                assert any((evaluation * vector)[0] != 0 for vector in kernel)

    # Alpha=0 in Rivoal's Theorem 8 gives weights log(1/t)^rho.  The
    # confluent moment matrix has sn independent conditions on sn+1
    # coefficients in the checked range: normality/perfectness gives one
    # denominator line, not a rank-d family at one multi-index.
    for number_of_weights in range(1, 5):
        for n in range(1, 5):
            degree = number_of_weights * n
            moment_map = sp.Matrix(
                [
                    [
                        sp.Rational(factorial(rho), (k + column + 1) ** (rho + 1))
                        for column in range(degree + 1)
                    ]
                    for rho in range(number_of_weights)
                    for k in range(n)
                ]
            )
            assert moment_map.rank() == degree
            assert len(moment_map.nullspace()) == 1


def check_actual_boundary_and_same_object_failure():
    samples = (
        (1, 2, 3, [5, 7, 11]),
        (2, 2, 4, [5, 7, 11]),
        (2, 3, 6, [7, 11, 13, 17]),
        (3, 3, 7, [11, 13, 17, 19]),
        (3, 4, 8, [11, 13, 17, 19, 23]),
    )
    summaries = []
    for A, B, T, nodes in samples:
        kernel = saturated_kernel_rows(origin_matrix(A, B, T))
        source_rank = len(kernel)
        coefficient_blocks = [coefficient_matrix(A, B, T, h) for h in range(A + 1)]
        assert all(block.rank() == B for block in coefficient_blocks)
        assert sp.Matrix.vstack(*coefficient_blocks).rank() >= source_rank - A
        assert coefficient_blocks[0][0, :] != sp.zeros(1, source_rank)

        # The actual truncation defect Q_0-A_0 also has a nonzero constant
        # on the saturated origin kernel; h=0 has no automatic X^h gain.
        defect_constants = []
        for vector in kernel:
            quotient = quotient_polynomial(vector, A, B, T, 0)
            analytic = analytic_quotient_series(vector, A, B, T, 0)
            defect_constants.append(sp.Poly(quotient - analytic, X).coeff_monomial(1))
        assert any(value != 0 for value in defect_constants)

        clean, boundary, beta, labels = selected_minor(A, B, T, nodes)
        quotient = annihilator(clean)
        dimension = quotient.rows
        assert dimension >= source_rank - A
        assert quotient * beta == quotient * boundary
        assert (quotient * boundary).rank() == dimension

        # Keep exactly the quotient metric from the adelic bundle.  It is a
        # contraction of the ambient Euclidean norm, so no metric change is
        # being smuggled into the negative result.
        metric = quotient_metric(quotient)
        projector = quotient.T * metric * quotient
        assert projector == projector.T
        assert projector * projector == projector
        for column in range(boundary.cols):
            vector = boundary[:, column]
            difference = (vector.T * vector)[0] - (vector.T * projector * vector)[0]
            assert difference >= 0

        local_lengths = {
            prime: projected_local_index(quotient, labels, prime, T)
            for prime in sorted({node for _h, node in labels})
        }
        assert any(length > 0 for length in local_lengths.values())

        # Replacing E_h(p) by its logarithmic Pade linear form introduces
        # log(1-1/p).  The coefficient of at least one such formal logarithm
        # survives the same quotient.  Hence this is a different section,
        # not an estimate of theta_I=Z_I R_I.
        surviving_log_coefficients = []
        for prime in local_lengths:
            selector = sp.diag(
                *[1 if node == prime else 0 for _h, node in labels]
            )
            surviving_log_coefficients.append(quotient * selector * boundary)
        assert any(matrix != sp.zeros(dimension, source_rank) for matrix in surviving_log_coefficients)

        # The rational polynomial part also introduces the independent
        # logarithmic-Pade clearing; it is not part of the original packet
        # clearing or of the tropical local length.
        q_rows = sp.zeros(len(labels), source_rank)
        for row, (h, node) in enumerate(labels):
            for column, vector in enumerate(kernel):
                polynomial = boundary_polynomial(vector, A, B, T, h)
                q_rows[row, column] = node**h * log_pade_Q(polynomial, node)
        coefficient_clearing = common_denominator(sp.Matrix.vstack(*coefficient_blocks))
        residual_q_clearing = common_denominator(coefficient_clearing * q_rows)
        universal_q_clearing = lcm(*range(1, B))
        assert universal_q_clearing % residual_q_clearing == 0

        summaries.append(
            (
                A,
                B,
                T,
                source_rank,
                dimension,
                coefficient_clearing,
                residual_q_clearing,
                local_lengths,
            )
        )
    return summaries


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "RIVOAL_2015_BOUNDARY_ANALYTIC_ESTIMATE:          DIRECT_TRANSFER_FALSE",
        "RIVOAL_SMALL_OBJECT_EQUALS_ACTUAL_THETA:         FALSE",
        "FIXED_QUOTIENT_METRIC_CHANGED:                   FALSE",
        "FIXED_QUOTIENT_PROJECTION_CONTRACTIVE:           TRUE",
        "ORDINARY_LOG_REMAINDER_INTEGRAL:                 EXACT",
        "H0_NORMALIZED_TAYLOR_REMAINDER_LIMIT:            NONZERO",
        "ACTUAL_E0_CONSTANT_FUNCTIONAL:                   NONZERO_IN_SAMPLES",
        "RIVOAL_FIXED_MULTIINDEX_DENOMINATOR_RANK:        ONE_IF_PERFECT",
        "PERFECTNESS_SUPPLIES_D_EXTERIOR_DIRECTIONS:      FALSE",
        "ACTUAL_BOUNDARY_RANK_REQUIRED:                   AT_LEAST_R_MINUS_A",
        "ORDINARY_LOG_COMMON_CLEARING:                    LCM_1_TO_B_MINUS_1",
        "EXACT_LOCAL_EXPONENT_RETAINED_ONLY_FOR_ORIGINAL_THETA: TRUE",
        "STRICT_BUDGET_FROM_RIVOAL:                       NOT_AVAILABLE",
        "BOUNDARY_ROY_ANALYTIC_ESTIMATE:                  OPEN",
        "SCHANUEL_PROVED:                                 FALSE",
        "theta_I=Z_I R_I",
    )
    for marker in markers:
        assert marker in text, marker


if __name__ == "__main__":
    check_ordinary_log_remainders()
    check_moment_rank_dichotomy()
    summaries = check_actual_boundary_and_same_object_failure()
    check_report_contract()
    print("RIVOAL_MULTIPLE_ORTHOGONAL_BOUNDARY_NOGO_AUDIT=PASS")
    for summary in summaries:
        print(summary)
    print("RIVOAL_SMALL_OBJECT_EQUALS_ACTUAL_THETA=FALSE")
    print("FIXED_QUOTIENT_METRIC_CHANGED=FALSE")
    print("STRICT_BUDGET_FROM_RIVOAL=NOT_AVAILABLE")
    print("BOUNDARY_ROY_ANALYTIC_ESTIMATE=OPEN")
    print("SCHANUEL_PROVED=FALSE")
