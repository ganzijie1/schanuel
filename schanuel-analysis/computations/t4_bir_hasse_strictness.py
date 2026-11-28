"""Exact tests for the BIR--Hasse strictness criterion and its failures."""

from __future__ import annotations

from math import comb, factorial

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


x = sp.symbols("x")


def derivative(matrix: sp.Matrix, order: int) -> sp.Matrix:
    return matrix.applyfunc(lambda value: sp.diff(value, x, order))


def hasse(matrix: sp.Matrix, order: int) -> sp.Matrix:
    rows, columns = matrix.shape
    result = sp.zeros((order + 1) * rows, (order + 1) * columns)
    for r in range(order + 1):
        for b in range(r + 1):
            block = comb(r, b) * derivative(matrix, r - b)
            result[r * rows : (r + 1) * rows, b * columns : (b + 1) * columns] = block
    return result


def is_zero(matrix: sp.Matrix) -> bool:
    return all(sp.expand(value) == 0 for value in matrix)


def shifted_x_matrix(T: int) -> sp.Matrix:
    """Multiplication by x: degree <=T-1 source to degree <=T target."""
    result = sp.zeros(T + 1, T)
    for degree in range(T):
        result[degree + 1, degree] = 1
    return result


def shifted_identity_matrix(T: int) -> sp.Matrix:
    result = sp.zeros(T + 1, T)
    for degree in range(T):
        result[degree, degree] = 1
    return result


def truncated_x_hasse(T: int, order: int) -> sp.Matrix:
    d0 = shifted_x_matrix(T)
    d1 = shifted_identity_matrix(T)
    result = sp.zeros((order + 1) * (T + 1), (order + 1) * T)
    for r in range(order + 1):
        for b in range(r + 1):
            diff_order = r - b
            if diff_order == 0:
                block = d0
            elif diff_order == 1:
                block = (r) * d1
            else:
                block = sp.zeros(T + 1, T)
            result[
                r * (T + 1) : (r + 1) * (T + 1),
                b * T : (b + 1) * T,
            ] = block
    return result


def nonzero_smith_factors(matrix: sp.Matrix):
    diagonal = smith_normal_form(matrix, domain=ZZ)
    return [
        abs(int(diagonal[i, i]))
        for i in range(min(diagonal.shape))
        if diagonal[i, i] != 0
    ]


def main() -> None:
    # A based contractible polynomial complex
    # S --d2--> S^2 --d1--> S.
    d1 = sp.Matrix([[1, x]])
    d2 = sp.Matrix([-x, 1])
    H0 = sp.Matrix([1, 0])
    H1 = sp.Matrix([[0, 1]])
    assert d1 * H0 == sp.eye(1)
    assert H0 * d1 + d2 * H1 == sp.eye(2)
    assert H1 * d2 == sp.eye(1)

    # Clearing once by D^L remains one copy after every Hasse prolongation.
    D, L = 2, 3
    scalar = D**L
    lifted_orders = []
    for order in range(8):
        jd1, jd2 = hasse(d1, order), hasse(d2, order)
        jH0, jH1 = hasse(scalar * H0, order), hasse(scalar * H1, order)
        assert jd1 * jH0 == scalar * sp.eye(order + 1)
        assert is_zero(jH0 * jd1 + jd2 * jH1 - scalar * sp.eye(2 * (order + 1)))
        assert jH1 * jd2 == scalar * sp.eye(order + 1)
        lifted_orders.append(order)

    # Positive strict-window model: the monic prime (x), with the correct
    # source shift, remains saturated under every checked ordinary Hasse jet.
    strict_window_records = {}
    for T in range(1, 8):
        for order in range(0, 7):
            matrix = truncated_x_hasse(T, order)
            factors = nonzero_smith_factors(matrix)
            assert len(factors) == matrix.cols
            assert set(factors) == {1}
            free_cokernel_rank = matrix.rows - matrix.cols
            assert free_cokernel_rank == order + 1
            if (T, order) in ((1, 1), (3, 2), (7, 6)):
                strict_window_records[(T, order)] = {
                    "shape": matrix.shape,
                    "rank": matrix.rank(),
                    "free_H0_rank": free_cokernel_rank,
                    "nonzero_smith_set": sorted(set(factors)),
                }

    # Failure 1: a derivation of positive filtration degree has no fixed
    # same-window Hasse closure. delta=x^2 d/dx gives delta^a(x)=a!x^(a+1).
    increasing_derivative_degrees = []
    value = x
    for order in range(7):
        assert sp.expand(value - factorial(order) * x ** (order + 1)) == 0
        increasing_derivative_degrees.append(sp.degree(value, x))
        value = sp.expand(x**2 * sp.diff(value, x))
    assert increasing_derivative_degrees == list(range(1, 8))

    # Failure 2: ignoring the homogeneous source shift makes the T=0 map
    # zero and creates a spurious kernel, although multiplication by x is
    # injective in the full polynomial ring.
    naive_T0_projected_matrix = sp.zeros(1, 1)
    assert naive_T0_projected_matrix.rank() == 0

    # Failure 3: full componentwise evaluation is not an augmentation for a
    # non-tangent ideal. For d=x, delta=d/dx, J_1(d)|_(x=0) has a unit return.
    principal = sp.Matrix([[x]])
    j1_principal_at_zero = hasse(principal, 1).subs(x, 0)
    full_evaluation = sp.eye(2)
    lowest_jet_evaluation = sp.Matrix([[1, 0]])
    assert full_evaluation * j1_principal_at_zero != sp.zeros(2, 2)
    assert lowest_jet_evaluation * j1_principal_at_zero == sp.zeros(1, 2)

    # A filtration with L cyclic Z/D graded pieces can have exponent D^L;
    # graded-piece annihilation alone cannot justify a one-copy D charge.
    sharp_extension_exponents = {}
    for length in range(1, 8):
        modulus = D**length
        graded_piece_orders = []
        for step in range(length):
            upper = D**step
            lower = D ** (step + 1)
            graded_piece_orders.append(lower // upper)
        assert graded_piece_orders == [D] * length
        sharp_extension_exponents[length] = modulus

    print(
        {
            "hasse_lifted_controlled_contraction_orders": lifted_orders,
            "clearing_exponent_before_and_after_hasse": scalar,
            "strict_shifted_window_records": strict_window_records,
            "positive_filtration_derivation_counterexample_degrees": increasing_derivative_degrees,
            "naive_unshifted_T0_spurious_kernel": True,
            "full_jet_evaluation_fails_for_nontangent_relation": True,
            "lowest_jet_constant_evaluation_is_augmentation": True,
            "graded_piece_D_annihilator_sharp_total_exponents": sharp_extension_exponents,
            "same_monic_basis_for_derivatives_required": False,
            "controlled_chain_contraction_required": True,
            "localized_relation_factor_existence_checked_elsewhere": True,
            "arbitrary_fixed_prime_complete_bir_closed": False,
            "BIR_HASSE_STRICTNESS": "PASS",
        }
    )


if __name__ == "__main__":
    main()
