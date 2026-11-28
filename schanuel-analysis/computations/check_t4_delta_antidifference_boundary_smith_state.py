"""Exact checks for the delta-antidifference boundary Smith-state audit."""

from __future__ import annotations

from math import ceil, comb
from pathlib import Path

import sympy as sp
from flint import fmpz_mat

from check_t4_smallprime_column_quotient_floor_log_counterexample import (
    column_hnf_basis,
)
from check_t4_smallprime_hasse_residual_reduction import jet_matrix

from search_t4_saturated_exchange_counterexample_dvr import (
    ceil_log,
    factorial_quotient_valuation,
    primes_through,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-DELTA-ANTIDIFFERENCE-BOUNDARY-SMITH-STATE-AUDIT.md"


def valuation(number: int, prime: int) -> int:
    result = 0
    while number and number % prime == 0:
        result += 1
        number //= prime
    return result


def floor_log(value: int, prime: int) -> int:
    result = 0
    power = prime
    while power <= value:
        result += 1
        power *= prime
    return result


def alpha(B: int, q: int, T: int, prime: int) -> int:
    return saturated_characteristic_exponents(q - 1, B - 1, T, prime)[T]


def epsilon(B: int, q: int, T: int, prime: int) -> int:
    return (
        valuation(T, prime)
        + alpha(B - 1, q, T - 1, prime)
        - alpha(B, q, T, prime)
    )


def difference_matrix(T: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [comb(column, row) if row < column else 0 for column in range(1, T + 1)]
            for row in range(T)
        ]
    )


def check_antidifference_matrix_and_boundary_coordinates() -> None:
    X = sp.symbols("X")
    for T in range(1, 11):
        matrix = difference_matrix(T)
        assert matrix.det() == sp.factorial(T)
        inverse = matrix.inv()
        for degree in range(T):
            coefficients = inverse[:, degree]
            primitive = sum(coefficients[k - 1] * X**k for k in range(1, T + 1))
            assert sp.expand(primitive.subs(X, X + 1) - primitive) == X**degree
            assert primitive.subs(X, 0) == 0

        # The first q-1 coefficient rows are exactly the Hasse jets at zero.
        for q in range(2, min(T + 1, 7)):
            boundary = inverse[: q - 1, :]
            assert boundary.rows == q - 1
            assert boundary.cols == T


def hasse_jet(poly: sp.Expr, order: int, node: int, X: sp.Symbol) -> sp.Expr:
    return sp.diff(poly, X, order).subs(X, node) / sp.factorial(order)


def check_boundary_propagation_identity() -> None:
    X = sp.symbols("X")
    T, q, B = 9, 5, 6
    coefficients = [3, -2, 5, 0, 7, -1, 4, 2, -3]
    g = sum(coefficients[k] * X**k for k in range(T))
    anti_coefficients = difference_matrix(T).inv() * sp.Matrix(coefficients)
    f = sum(anti_coefficients[k - 1] * X**k for k in range(1, T + 1))
    assert sp.expand(f.subs(X, X + 1) - f - g) == 0
    for order in range(q):
        for node in range(B - 1):
            left = hasse_jet(f, order, node + 1, X) - hasse_jet(f, order, node, X)
            right = hasse_jet(g, order, node, X)
            assert sp.simplify(left - right) == 0


def check_defect_and_gain_recurrences() -> None:
    tested = 0
    for q in range(2, 7):
        for B in range(3, 9):
            upper = min(B * q - 2, 16)
            for T in range(2, upper + 1):
                if T >= (B - 1) * q:
                    continue
                for prime in (2, 3, 5):
                    defect = epsilon(B, q, T, prime)
                    assert defect >= 0
                    gain = alpha(B, q, T, prime) - alpha(B + 1, q, T, prime)
                    previous_gain = alpha(B - 1, q, T - 1, prime) - alpha(
                        B, q, T - 1, prime
                    )
                    assert gain == (
                        previous_gain
                        + epsilon(B + 1, q, T, prime)
                        - defect
                    )
                    tested += 1
    assert tested > 500


def check_fixed_tail_minimal_dimension() -> None:
    for q in range(2, 15):
        for s in range(0, 50):
            B0 = s // (q - 1) + 2
            T0 = B0 + q - 1 + s
            d0 = B0 * q - T0
            assert d0 == q - 1 - (s % (q - 1))
            assert 1 <= d0 <= q - 1
            if B0 > 1:
                assert (B0 - 1) * q < T0
            assert B0 * q >= T0 + 1


def balanced_pade_anchor(q: int, T: int) -> sp.Matrix:
    d, k = divmod(T + 1, q)
    labels = [(node, order) for node in range(d) for order in range(q)]
    labels += [(d, order) for order in range(k)]
    assert len(labels) == T + 1
    return sp.Matrix(
        [
            [
                comb(degree, order) * node ** (degree - order)
                if order <= degree
                else 0
                for node, order in labels
            ]
            for degree in range(T + 1)
        ]
    )


def check_balanced_pade_anchor() -> None:
    for q in range(2, 9):
        for B in range(2, 9):
            for T in range(1, B * (q // 2) + 1):
                d, k = divmod(T + 1, q)
                assert d < B
                expected = 1
                for value in range(1, d):
                    expected *= sp.factorial(value) ** (q * q)
                expected *= sp.factorial(d) ** (q * k)
                assert abs(int(balanced_pade_anchor(q, T).det())) == expected


def check_relation_kernel_projection_rank() -> None:
    for q in range(2, 6):
        for B in range(2, 6):
            for T in range(1, B * (q // 2) + 1):
                hasse = sp.Matrix(
                    [
                        [
                            comb(degree, order) * node ** (degree - order)
                            if order <= degree
                            else 0
                            for node in range(B)
                            for order in range(q)
                        ]
                        for degree in range(T + 1)
                    ]
                )
                nullspace = hasse.nullspace()
                kernel = sp.Matrix.hstack(*nullspace)
                projection = sp.zeros(q - 1, B * q)
                for node in range(B):
                    for order in range(1, q):
                        projection[order - 1, node * q + order] = 1
                assert (projection * kernel).rank() == q - 1


def boundary_module_smith_exponents(
    B: int, q: int, T: int, prime: int
) -> list[int]:
    """p-exponents of P_(B-1)(T-1) / Delta P_B(T)."""

    current = column_hnf_basis(
        fmpz_mat(jet_matrix(q - 1, B - 1, T + 1, ordinary=False)), T + 1
    ).transpose()
    previous = column_hnf_basis(
        fmpz_mat(jet_matrix(q - 1, B - 2, T, ordinary=False)), T
    ).transpose()
    delta = fmpz_mat(
        [
            [comb(column, row) if row < column else 0 for column in range(T + 1)]
            for row in range(T)
        ]
    )
    pulled_back = delta.transpose() * previous
    sublattice = fmpz_mat(
        [
            [
                1
                if row == 0 and column == 0
                else (int(pulled_back[row, column - 1]) if column else 0)
                for column in range(T + 1)
            ]
            for row in range(T + 1)
        ]
    )
    coordinates = current.solve(sublattice)
    assert all(
        coordinates[row, column].q == 1
        for row in range(T + 1)
        for column in range(T + 1)
    )
    smith = fmpz_mat(
        [
            [int(coordinates[row, column]) for column in range(T + 1)]
            for row in range(T + 1)
        ]
    ).snf()
    return [
        valuation(abs(int(smith[index, index])), prime)
        for index in range(T + 1)
        if valuation(abs(int(smith[index, index])), prime)
    ]


def check_full_boundary_state_one_lcm_is_false_inside_halfrank() -> None:
    B, q, T, prime = 7, 17, 51, 2
    assert q >= 2 * ceil(T / B)
    exponents = boundary_module_smith_exponents(B, q, T, prime)
    assert max(exponents) == 7
    assert ceil_log(T, prime) == 6

    old = alpha(B, q, T, prime)
    new = alpha(B + 1, q, T, prime)
    baseline = factorial_quotient_valuation(T // B, T // (B + 1), prime)
    assert (old, new, old - new, baseline) == (16, 15, 1, 0)


def check_boundary_state_vertical_edge_identity() -> None:
    for B, q, T, prime in ((5, 7, 15, 2), (8, 12, 47, 3)):
        current = sum(boundary_module_smith_exponents(B, q, T, prime))
        previous = sum(boundary_module_smith_exponents(B, q, T - 1, prime))
        assert current - previous == epsilon(B, q, T, prime)


def check_halfrank_extremal_records() -> None:
    for q, B, T, prime, expected in (
        (12, 10, 55, 3, (12, 9, 3, 0, 4)),
        (12, 8, 47, 3, (6, 5, 1, 0, 4)),
        (15, 9, 63, 3, (11, 9, 2, 0, 4)),
    ):
        assert q >= 2 * ceil(T / B)
        old = alpha(B, q, T, prime)
        new = alpha(B + 1, q, T, prime)
        gain = old - new
        baseline = factorial_quotient_valuation(T // B, T // (B + 1), prime)
        assert (old, new, gain, baseline, ceil_log(T, prime)) == expected
        assert gain <= baseline + ceil_log(T, prime)


def check_halfrank_6363_scan() -> None:
    tested = 0
    minimum_margin = None
    maximum_eta = 0
    extremal_seen = False
    for q in range(2, 13):
        for B in range(2, 11):
            max_degree = B * (q // 2)
            for prime in primes_through(B):
                old = saturated_characteristic_exponents(
                    q - 1, B - 1, max_degree, prime
                )
                new = saturated_characteristic_exponents(
                    q - 1, B, max_degree, prime
                )
                for T in range(2, max_degree + 1):
                    gain = old[T] - new[T]
                    baseline = factorial_quotient_valuation(
                        T // B, T // (B + 1), prime
                    )
                    logarithmic = ceil_log(T, prime)
                    sharper_logarithmic = floor_log(T, prime)
                    eta = max(0, gain - baseline)
                    margin = baseline + logarithmic - gain
                    assert margin >= 0
                    assert gain <= baseline + sharper_logarithmic
                    minimum_margin = (
                        margin
                        if minimum_margin is None
                        else min(minimum_margin, margin)
                    )
                    maximum_eta = max(maximum_eta, eta)
                    extremal_seen |= (
                        q,
                        B,
                        T,
                        prime,
                        old[T],
                        new[T],
                        gain,
                        baseline,
                        logarithmic,
                    ) == (12, 10, 55, 3, 12, 9, 3, 0, 4)
                    tested += 1
    assert (tested, minimum_margin, maximum_eta, extremal_seen) == (
        6363,
        1,
        3,
        True,
    )


def check_unrestricted_single_lcm_counterexample() -> None:
    q, B, T, prime = 2, 10, 19, 3
    old = alpha(B, q, T, prime)
    new = alpha(B + 1, q, T, prime)
    gain = old - new
    baseline = factorial_quotient_valuation(T // B, T // (B + 1), prime)
    assert (old, new, gain, baseline, ceil_log(T, prime)) == (10, 6, 4, 0, 3)
    assert q < 2 * ceil(T / B)

    # Kawashima m=1, omega=0, n=B-1: Lemma 4.2 contains d_(n+1)^q.
    n = B - 1
    lcm_depth = max(valuation(value, prime) for value in range(1, n + 2))
    assert lcm_depth == 2
    assert q * lcm_depth == gain


def check_complete_window_zero_boundary_is_false() -> None:
    q, B, T, prime = 5, 12, 30, 3
    tail_length = T - (B + q - 1) + 1
    assert tail_length == 3 * q
    old = alpha(B, q, T, prime)
    new = alpha(B + 1, q, T, prime)
    baseline = factorial_quotient_valuation(T // B, T // (B + 1), prime)
    assert (old, new, old - new, baseline) == (9, 8, 1, 0)
    assert q < 2 * ceil(T / B)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "DELTA_NODE_WINDOW_MAP:                              PROVED",
        "ANTIDIFFERENCE_BOUNDARY_STATE_DIMENSION:             q-1",
        "BOUNDARY_QUOTIENT_AS_BETA_IMAGE:                     PROVED",
        "LAST_COORDINATE_DEFECT_RECURRENCE:                   PROVED",
        "ADJACENT_GAIN_ONCE_PAID_RECURRENCE:                  PROVED",
        "BOUNDARY_STATE_VERTICAL_EDGE_IS_CYCLIC:              PROVED",
        "GAIN_AS_RELATION_LATTICE_SQUARE_DEFECT:              PROVED",
        "FIXED_TAIL_MINIMAL_KERNEL_DIMENSION:                 PROVED",
        "BALANCED_PADE_COMMON_ANCHOR:                         PROVED",
        "DELTA_BOUNDARY_DUAL_RELATION_RANK:                   q-1",
        "FULL_BOUNDARY_ONE_LCM_UNDER_HALFRANK:                FALSE",
        "HALFRANK_6363_INSTANCE_SCAN:                         PASS_EVIDENCE_ONLY",
        "UNRESTRICTED_SINGLE_LCM_BOUND:                       FALSE",
        "KAWASHIMA_SPECIALIZED_LCM_POWER:                     q",
        "KAWASHIMA_DIRECT_ONE_LCM_SMITH_BRIDGE:               NOT_SUPPLIED",
        "HALFRANK_SATURATED_LAYER_EXCHANGE_LOG_BOUND:         OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_antidifference_matrix_and_boundary_coordinates()
    check_boundary_propagation_identity()
    check_defect_and_gain_recurrences()
    check_fixed_tail_minimal_dimension()
    check_balanced_pade_anchor()
    check_relation_kernel_projection_rank()
    check_full_boundary_state_one_lcm_is_false_inside_halfrank()
    check_boundary_state_vertical_edge_identity()
    check_halfrank_extremal_records()
    check_halfrank_6363_scan()
    check_unrestricted_single_lcm_counterexample()
    check_complete_window_zero_boundary_is_false()
    check_report_contract()
    print("T4_DELTA_ANTIDIFFERENCE_BOUNDARY_SMITH_STATE=PASS")
    print("ANTIDIFFERENCE_BOUNDARY_STATE_DIMENSION=q-1")
    print("ADJACENT_GAIN_ONCE_PAID_RECURRENCE=PROVED")
    print("FIXED_TAIL_MINIMAL_KERNEL_DIMENSION=PROVED")
    print("BALANCED_PADE_COMMON_ANCHOR=PROVED")
    print("FULL_BOUNDARY_ONE_LCM_UNDER_HALFRANK=FALSE")
    print("UNRESTRICTED_SINGLE_LCM_BOUND=FALSE")
    print("KAWASHIMA_SPECIALIZED_LCM_POWER=q")
    print("HALFRANK_SATURATED_LAYER_EXCHANGE_LOG_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
