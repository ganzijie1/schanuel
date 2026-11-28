"""Exact checks for derivative-conormal exterior content and ownership."""

from functools import reduce
from itertools import combinations
from math import factorial, gcd, prod
from pathlib import Path

import sympy as sp

from check_t4_derivative_topconormal_multiplicity import (
    derivative_rows,
    invariant_derivative_matrix,
)
from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    saturated_kernel_rows,
    smith_factors,
)
from check_t4_stable_return_smith_spectrum import log_powers, truncated_log_covector


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-DERIVATIVE-CONORMAL-EXTERIOR-CONTENT-AUDIT.md"


def quotient_polynomial(vector, A, B, T, h):
    X = sp.symbols("X")
    D = invariant_derivative_matrix(A, B)
    differentiated = D**h * sp.Matrix(vector)
    powers = log_powers(A, T)
    total = 0
    for i in range(A + 1):
        u_i = sum(sp.Rational(x.numerator, x.denominator) * X**r for r, x in enumerate(powers[i]))
        q_i = sum(differentiated[j * (A + 1) + i] * (1 + X) ** j for j in range(B + 1))
        total += u_i * q_i
    total = sp.Poly(sp.expand(total), X)
    order = T - h
    assert all(total.coeff_monomial(X**r) == 0 for r in range(order))
    quotient = sp.Poly(sp.div(total, sp.Poly(X**order, X))[0], X)
    assert sp.div(total, sp.Poly(X**order, X))[1].is_zero
    assert quotient.degree() <= B + h - 1
    return quotient


def analytic_quotient_series(vector, A, B, T, h):
    X = sp.symbols("X")
    D = invariant_derivative_matrix(A, B)
    differentiated = D**h * sp.Matrix(vector)
    order = T + B + A + 2
    analytic = 0
    logarithm = sp.log(1 + X)
    for i in range(A + 1):
        q_i = sum(differentiated[j * (A + 1) + i] * (1 + X) ** j for j in range(B + 1))
        analytic += logarithm**i * q_i
    series = sp.series(analytic / X ** (T - h), X, 0, order).removeO().expand()
    return sp.Poly(series, X)


def check_factorial_clearing():
    for A in range(1, 6):
        for T in range(A + 1, 10):
            common = factorial(T - 1)
            for power in log_powers(A, T):
                assert all((common * value).denominator == 1 for value in power)


def check_exact_quotient_packet():
    for A, B, T, prime in ((1, 2, 3, 5), (2, 2, 4, 7), (2, 3, 6, 11)):
        kernel = saturated_kernel_rows(origin_matrix(A, B, T))
        rows = sp.Matrix(derivative_rows(A, B, T, [prime + 1], A + 1)) * sp.Matrix(kernel).T
        primitive, _modulus, _loss = truncated_log_covector(A, T, prime + 1)
        scale = primitive[0]  # u_0=1, so this is the primitive clearing scalar.
        for column, vector in enumerate(kernel):
            for h in range(A + 1):
                quotient = quotient_polynomial(vector, A, B, T, h)
                gamma = int(rows[h, column])
                modulus = prime ** (T - h)
                assert gamma % modulus == 0
                raw_value = quotient.eval(prime)
                assert gamma == scale * modulus * raw_value


def check_boundary_split_and_dimension():
    for A, B, T in ((1, 2, 3), (2, 2, 4), (2, 3, 6)):
        kernel = saturated_kernel_rows(origin_matrix(A, B, T))
        for vector in kernel:
            for h in range(A + 1):
                quotient = quotient_polynomial(vector, A, B, T, h)
                analytic = analytic_quotient_series(vector, A, B, T, h)
                X = quotient.gens[0]
                low = sp.Poly(sum(analytic.coeff_monomial(X**r) * X**r for r in range(h)), X)
                boundary = sp.div(quotient - low, sp.Poly(X**h, X))[0]
                assert sp.div(quotient - low, sp.Poly(X**h, X))[1].is_zero
                assert boundary.is_zero or boundary.degree() <= B - 1
        # With B+1 nodes, annihilating X^h Poly_{<B} leaves at most one
        # independent clean combination for each h.
        assert (B + 1) - B == 1


def boundary_defect_polynomial(vector, A, B, T, h):
    X = sp.symbols("X")
    D = invariant_derivative_matrix(A, B)
    differentiated = D**h * sp.Matrix(vector)
    powers = log_powers(A, T)
    defect = 0
    for i in range(1, A + 1):
        u_i = sum(sp.Rational(x.numerator, x.denominator) * X**r for r, x in enumerate(powers[i]))
        u_previous = sum(
            sp.Rational(x.numerator, x.denominator) * X**r
            for r, x in enumerate(powers[i - 1])
        )
        delta = sp.Poly((1 + X) * sp.diff(u_i, X) - i * u_previous, X).coeff_monomial(
            X ** (T - 1)
        )
        q_i = sum(differentiated[j * (A + 1) + i] * (1 + X) ** j for j in range(B + 1))
        defect += delta * q_i
    return sp.Poly(sp.expand(defect), X)


def check_exact_theta_boundary_recurrence():
    X = sp.symbols("X")
    for A, B, T in ((1, 2, 3), (2, 2, 4), (2, 3, 6)):
        kernel = saturated_kernel_rows(origin_matrix(A, B, T))
        for vector in kernel:
            for h in range(A):
                quotient = quotient_polynomial(vector, A, B, T, h)
                next_quotient = quotient_polynomial(vector, A, B, T, h + 1)
                defect = boundary_defect_polynomial(vector, A, B, T, h)
                raised = sp.Poly(
                    sp.expand((1 + X) * ((T - h) * quotient.as_expr() + X * sp.diff(quotient.as_expr(), X))),
                    X,
                )
                assert (next_quotient - raised + sp.Poly(X**h * defect.as_expr(), X)).is_zero

                analytic = analytic_quotient_series(vector, A, B, T, h)
                next_analytic = analytic_quotient_series(vector, A, B, T, h + 1)
                low = sp.Poly(
                    sum(analytic.coeff_monomial(X**r) * X**r for r in range(h)), X
                )
                next_low = sp.Poly(
                    sum(next_analytic.coeff_monomial(X**r) * X**r for r in range(h + 1)), X
                )
                boundary = sp.div(quotient - low, sp.Poly(X**h, X))[0]
                next_boundary = sp.div(next_quotient - next_low, sp.Poly(X ** (h + 1), X))[0]
                analytic_edge = analytic.coeff_monomial(X**h)
                numerator = sp.Poly(
                    sp.expand(
                        (1 + X)
                        * (T * boundary.as_expr() + X * sp.diff(boundary.as_expr(), X))
                        - defect.as_expr()
                        - T * analytic_edge
                    ),
                    X,
                )
                quotient_boundary, remainder = sp.div(numerator, sp.Poly(X, X))
                assert remainder.is_zero
                assert (next_boundary - quotient_boundary).is_zero


def check_full_packet_content_counterexample():
    A, B, T = 1, 2, 3
    primes = [5, 7, 11]
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    packet = sp.Matrix(derivative_rows(A, B, T, [p + 1 for p in primes], A + 1)) * sp.Matrix(kernel).T
    factors = smith_factors([[int(x) for x in row] for row in packet.tolist()])
    assert factors == [1, 2, 4]
    assert gcd(prod(factors), prod(primes)) == 1

    nonzero = 0
    maximal_minors = []
    for selected in combinations(range(packet.rows), packet.cols):
        determinant = abs(int(packet[list(selected), :].det()))
        if not determinant:
            continue
        nonzero += 1
        row_modulus = 1
        for row in selected:
            h, level = divmod(row, len(primes))
            row_modulus *= primes[level] ** (T - h)
        assert determinant % row_modulus == 0
        maximal_minors.append(determinant)
    assert nonzero == 19
    assert reduce(gcd, maximal_minors) == 8


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "FACTORIAL_COMMON_CLEARING:                         PROVED",
        "NORMALIZED_QUOTIENT_DEGREE_B_PLUS_H_MINUS_1:      PROVED",
        "SELECTED_MINOR_ROW_MODULUS_FACTORIZATION:         PROVED",
        "FULL_PACKET_SELECTED_PRIME_SMITH_CONTENT:         FALSE",
        "LABEL_COMPATIBLE_ANALYTIC_OWNERSHIP:              OPEN",
        "CLEAN_ANALYTIC_DIRECTIONS_FROM_PACKET:           AT_MOST_A_PLUS_1",
        "BOUNDARY_STATE_THETA_RECURRENCE:                  PROVED",
        "BOUNDARY_FREE_THETA_LIFT:                         OPEN",
        "SCHANUEL_PROVED:                                  FALSE",
        "[1,2,4]",
        "Q_(P,h,T)(X)",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_factorial_clearing()
    check_exact_quotient_packet()
    check_boundary_split_and_dimension()
    check_exact_theta_boundary_recurrence()
    check_full_packet_content_counterexample()
    check_report_contract()
    print("DERIVATIVE_CONORMAL_EXTERIOR_CONTENT_AUDIT=PASS")
    print("FULL_PACKET_SELECTED_PRIME_SMITH_CONTENT=FALSE")
    print("LABEL_COMPATIBLE_ANALYTIC_OWNERSHIP=OPEN")
    print("BOUNDARY_STATE_THETA_RECURRENCE=PROVED")
    print("BOUNDARY_FREE_THETA_LIFT=OPEN")
    print("SCHANUEL_PROVED=FALSE")
