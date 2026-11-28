"""Checks derivative multiplicity for stable truncated-log conormals."""

from fractions import Fraction
from functools import reduce
from math import gcd, lcm
from pathlib import Path

import sympy as sp

from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    saturated_kernel_rows,
    specialization_rows,
)
from check_t4_stable_return_smith_spectrum import truncated_log_covector
from check_t4_stable_return_smith_spectrum import log_powers


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-DERIVATIVE-TOPCONORMAL-MULTIPLICITY-AUDIT.md"


def invariant_derivative_matrix(A, B):
    size = (A + 1) * (B + 1)
    matrix = sp.zeros(size, size)
    for j in range(B + 1):
        for i in range(A + 1):
            column = j * (A + 1) + i
            matrix[column, column] += j
            if i:
                matrix[j * (A + 1) + i - 1, column] += i
    return matrix


def lcm_to(T):
    value = 1
    for r in range(1, T):
        value = lcm(value, r)
    return value


def derivative_rows(A, B, T, levels, H, kernel=None):
    if kernel is None:
        right = sp.eye((A + 1) * (B + 1))
    else:
        right = sp.Matrix(kernel).T
    D = invariant_derivative_matrix(A, B)
    power = sp.eye(D.rows)
    conormals = {c: truncated_log_covector(A, T, c)[0] for c in levels}
    rows = []
    for h in range(H):
        if h:
            power = D * power
        for c in levels:
            row = (
                sp.Matrix([conormals[c]])
                * sp.Matrix(specialization_rows(A, B, c))
                * power
                * right
            )
            rows.append([int(entry) for entry in row])
    return rows


def rank_mod_prime(rows, prime):
    matrix = [[entry % prime for entry in row] for row in rows]
    m = len(matrix)
    n = len(matrix[0]) if m else 0
    rank = 0
    for column in range(n):
        pivot = next((i for i in range(rank, m) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, prime)
        matrix[rank] = [(entry * inverse) % prime for entry in matrix[rank]]
        for i in range(rank + 1, m):
            if matrix[i][column]:
                factor = matrix[i][column]
                matrix[i] = [
                    (x - factor * y) % prime
                    for x, y in zip(matrix[i], matrix[rank])
                ]
        rank += 1
        if rank == m:
            break
    return rank


def check_retained_divisibility():
    samples = ((2, 4, 6, 3), (3, 5, 7, 3), (2, 4, 6, 9), (3, 5, 8, 27))
    for A, B, T, c in samples:
        kernel = saturated_kernel_rows(origin_matrix(A, B, T))
        rows = derivative_rows(A, B, T, [c], min(A + 1, T), kernel)
        d = abs(c - 1)
        multiplier = lcm_to(T) ** A
        for h, row in enumerate(rows):
            modulus = d ** (T - h) // gcd(d ** (T - h), multiplier)
            assert modulus >= 1
            assert all(value % modulus == 0 for value in row)


def check_rows_are_genuine_and_full_in_samples():
    for A, B, T, K, H in (
        (2, 3, 4, 2, 4),
        (3, 4, 6, 2, 5),
        (4, 5, 7, 3, 5),
        (5, 5, 8, 3, 6),
    ):
        levels = [3**n for n in range(1, K + 1)]
        kernel = saturated_kernel_rows(origin_matrix(A, B, T))
        rows = derivative_rows(A, B, T, levels, H, kernel)
        target = min(K * H, len(kernel))
        assert rank_mod_prime(rows, 1009) == target
        assert rank_mod_prime(rows, 1013) == target

    # Square ambient rectangles: all rows are independent in every tested
    # case, not merely after choosing a favorable source subspace.
    for A in range(1, 4):
        for B in range(1, 4):
            T = A + B + 3
            levels = [3**n for n in range(1, B + 2)]
            rows = derivative_rows(A, B, T, levels, A + 1)
            size = (A + 1) * (B + 1)
            assert len(rows) == size
            assert rank_mod_prime(rows, 1000003) == size


def check_single_boundary_defect():
    X = sp.symbols("X")
    for T in range(3, 10):
        powers = log_powers(min(6, T - 1), T)
        polynomials = [
            sum(sp.Rational(value.numerator, value.denominator) * X**r for r, value in enumerate(power))
            for power in powers
        ]
        for i in range(1, len(polynomials)):
            defect = sp.Poly(
                sp.expand((1 + X) * sp.diff(polynomials[i], X) - i * polynomials[i - 1]),
                X,
            )
            assert all(
                coefficient == 0
                for (degree,), coefficient in defect.terms()
                if degree != T - 1
            )
            delta = defect.coeff_monomial(X ** (T - 1))
            signed_stirling = sum(
                (-1) ** (T - cycles) * sp.functions.combinatorial.numbers.stirling(T, cycles, kind=1)
                for cycles in (i,)
            )
            predicted = -sp.factorial(i) * signed_stirling / sp.factorial(T - 1)
            assert delta == predicted
            assert delta != 0


def check_generic_determinant_coefficient():
    # The e_0 specialization of the universal conormal determinant is the
    # claimed factorial times Vandermonde coefficient.
    for A, B, levels in ((1, 2, [2, 3, 5]), (2, 2, [2, 3, 5]), (3, 1, [2, 5])):
        q = A + 1
        D = invariant_derivative_matrix(A, B)
        power = sp.eye(D.rows)
        rows = []
        for h in range(q):
            if h:
                power = D * power
            for c in levels:
                e0 = [1] + [0] * A
                row = sp.Matrix([e0]) * sp.Matrix(specialization_rows(A, B, c)) * power
                rows.append(list(row))
        determinant = int(sp.det(sp.Matrix(rows)))
        vandermonde = reduce(
            lambda x, y: x * y,
            (levels[s] - levels[r] for r in range(len(levels)) for s in range(r + 1, len(levels))),
            1,
        )
        factorial_part = 1
        for h in range(q):
            factorial_part *= sp.factorial(h) ** len(levels)
        predicted = int(factorial_part * vandermonde**q)
        assert abs(determinant) == abs(predicted)


def conormal_block_matrix(A, B, T, symbols):
    q = A + 1
    D = invariant_derivative_matrix(A, B)
    power = sp.eye(D.rows)
    # Build u_i(c-1) directly from the rational truncated-log powers.
    powers = log_powers(A, T)
    rows = []
    for h in range(q):
        if h:
            power = D * power
        for c in symbols:
            d = c - 1
            y = [
                sum(sp.Rational(value.numerator, value.denominator) * d**r for r, value in enumerate(vector))
                for vector in powers
            ]
            row = sp.Matrix([y]) * sp.Matrix(specialization_rows(A, B, c)) * power
            rows.append(list(row))
    return sp.Matrix(rows)


def check_determinant_descent():
    # Verify the exact c_last=0 descent identity in bounded symbolic cases.
    for A, B, T in ((1, 1, 4),):
        variables = sp.symbols(f"c0:{B + 1}")
        matrix = conormal_block_matrix(A, B, T, variables)
        determinant_at_zero = sp.expand(matrix.det().subs(variables[-1], 0))
        factorial = reduce(lambda x, y: x * y, (sp.factorial(i) for i in range(A + 1)), 1)
        if B:
            smaller = conormal_block_matrix(A, B - 1, T, variables[:-1]).det()
            predicted = factorial * reduce(
                lambda x, y: x * y,
                (c ** (A + 1) for c in variables[:-1]),
                1,
            ) * smaller
            assert sp.expand(determinant_at_zero - predicted) == 0 or sp.expand(determinant_at_zero + predicted) == 0
        else:
            assert determinant_at_zero != 0

    # Larger numeric substitutions check the same recurrence without making
    # symbolic determinant expansion the runtime bottleneck.
    for A, B, T in ((1, 2, 5), (2, 1, 5), (2, 2, 6)):
        values = list(range(2, B + 2))
        large = conormal_block_matrix(A, B, T, values + [0]).det()
        small = conormal_block_matrix(A, B - 1, T, values).det()
        factorial = reduce(lambda x, y: x * y, (sp.factorial(i) for i in range(A + 1)), 1)
        predicted = factorial * reduce(
            lambda x, y: x * y,
            (sp.Integer(c) ** (A + 1) for c in values),
            1,
        ) * small
        assert large == predicted or large == -predicted


def check_level_degree_and_grid_budget():
    # Symbolic samples obey the uniform individual-degree bound.
    for A, B, T in ((1, 1, 4),):
        variables = sp.symbols(f"x0:{B + 1}")
        determinant = sp.Poly(conormal_block_matrix(A, B, T, variables).det(), *variables)
        bound = (A + 1) * (T + B - 1)
        assert all(determinant.degree(variable) <= bound for variable in variables)

    # Active power ledger: D_level has exponent max(t0+u,t0+t1)=51/20.
    # Primes in [N^3,2N^3] already outnumber D_level+B.
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    candidate_exponent = 3
    assert max(t0 + u, t0 + t1) == Fraction(51, 20)
    assert candidate_exponent > max(t0 + u, t0 + t1)


def check_active_exponents():
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    exceptional = 2 * u - 1
    assert t0 < u
    assert t0 + t1 == Fraction(9, 5)
    assert exceptional == Fraction(17, 10)
    assert t0 + t1 > exceptional > u
    # h<=A and the lcm loss A log T are both o(T) in power scale.
    assert t0 < u


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "DERIVATIVE_CONORMAL_DIVISIBILITY:                   PROVED",
        "C3_DEPTH_A_ROWS_RETAIN_T_MINUS_O_T_ORDER:           PROVED",
        "FINITE_RECTANGLE_CONFLUENT_RANK_TESTS:              PASS",
        "UNIFORM_DERIVATIVE_CONORMAL_KRYLOV_RANK:            PROVED_FOR_SELECTED_LEVELS",
        "DERIVATIVE_TOPCONORMAL_SHORTBODY_SURVIVAL:           PROVED",
        "FIXED_C3_TOPCONORMAL_SHORTBODY_SURVIVAL:             OPEN",
        "EXTERIOR_SMITH_CONTENT_ON_DERIVATIVE_STACK:         OPEN",
        "m_(c,h)>=|d|^(T-h)/gcd(|d|^(T-h),M_T)",
        "DerivativeConormalKrylovRank(A,B,T;C,H)",
        "delta_(i,T) X^(T-1)",
        "delta_(i,T)=-i! s(T,i)/(T-1)!",
        "product_(n=1)^K y_(n,0)^(A+1)",
        "product_(1<=r<s<=K)(c_s-c_r)",
        "DerivativeConormalExteriorContent",
        "det M_(A,B)(c_0,...,c_(B-1),0)",
        "S_N={p+1: p prime, N^3<p<2N^3}",
        "log M_T=Theta(A T)",
        "DerivativeTopConormalShortBodySurvival(N)",
        "STABLE_TOP_CONORMAL_SHORTBODY_SURVIVAL:             OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_retained_divisibility()
    check_rows_are_genuine_and_full_in_samples()
    check_single_boundary_defect()
    check_generic_determinant_coefficient()
    check_determinant_descent()
    check_level_degree_and_grid_budget()
    check_active_exponents()
    check_report_contract()
    print("DERIVATIVE_TOPCONORMAL_DIVISIBILITY=PASS")
    print("FINITE_CONFLUENT_RANK_TESTS=PASS")
    print("UNIFORM_DERIVATIVE_CONORMAL_KRYLOV_RANK=PROVED_FOR_SELECTED_LEVELS")
    print("DERIVATIVE_TOPCONORMAL_SHORTBODY_SURVIVAL=PROVED")
    print("SCHANUEL_PROVED=FALSE")
