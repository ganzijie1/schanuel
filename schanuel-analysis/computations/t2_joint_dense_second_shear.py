"""Exact rank certificate for the dense second T2 formal shear.

This script reconstructs only the calibrated ten-dimensional joint-bulk
operator at z=1.  It extracts the order-two and order-one coefficients after
each exact first-shear branch and solves the linear order-e homological
system.  No 45-dimensional compound matrix is formed.
"""

from __future__ import annotations

import sympy as sp

from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J
from t2_weighted_kernel_block import polynomial_kernel_solution


def calibrated_step(e: sp.Symbol) -> sp.Matrix:
    """Return F_(e-2)^(-1) D_(1+1/e) F_(e-2) M_e exactly."""
    section_variable, _, quotient_action, section, _, _ = construct_section()
    section = section.subs(section_variable, e)
    flag = constant_flag_basis()
    moving = sp.diag(sp.Matrix([[1, 0], [e, 1]]), sp.eye(6))
    frame = section.row_join(kernel_basis() * flag * moving)

    kernel_variable, _, _, numerator, denominator = polynomial_kernel_solution()
    flagged = (
        flag.inv() * numerator.subs(kernel_variable, e) * flag
        / denominator.subs(kernel_variable, e)
    )
    kernel_step = moving.subs(e, e - 2).inv() * flagged * moving
    mode_step = sp.diag(quotient_action, kernel_step)
    output_frame = frame.subs(e, e - 2)
    colour = sp.diag(*[(1 + 1 / e) ** weight for weight in UPPER_COL_J])
    connection = output_frame.inv(method="DM") * colour * output_frame
    return connection * mode_step


def leading_pair(value: sp.Expr, e: sp.Symbol) -> tuple[int, sp.Expr, sp.Expr]:
    """Return Laurent order and its two top coefficients at infinity."""
    if value == 0:
        return -10**9, sp.S.Zero, sp.S.Zero
    numerator, denominator = sp.fraction(sp.cancel(value))
    numerator = sp.Poly(numerator, e)
    denominator = sp.Poly(denominator, e)
    numerator_degree = numerator.degree()
    denominator_degree = denominator.degree()
    order = numerator_degree - denominator_degree
    n0 = numerator.nth(numerator_degree)
    n1 = numerator.nth(numerator_degree - 1)
    d0 = denominator.nth(denominator_degree)
    d1 = denominator.nth(denominator_degree - 1)
    leading = sp.cancel(n0 / d0)
    subleading = sp.cancel((n1 * d0 - n0 * d1) / d0**2)
    return order, leading, subleading


def branch_coefficients(step: sp.Matrix, e: sp.Symbol, c: sp.Rational):
    h3 = sp.zeros(10)
    h3[3, 0], h3[3, 1] = sp.Rational(40, 3), -128
    left = sp.eye(10) - c * (e - 2) ** 2 * h3
    right = sp.eye(10) + c * e**2 * h3
    transformed = left * step * right
    a2, a1 = sp.zeros(10), sp.zeros(10)
    for row in range(10):
        for column in range(10):
            order, leading, subleading = leading_pair(transformed[row, column], e)
            assert order <= 2
            if order == 2:
                a2[row, column], a1[row, column] = leading, subleading
            elif order == 1:
                a1[row, column] = leading
    return a2, a1


def homological_matrix(a2: sp.Matrix, a1: sp.Matrix):
    """Matrix of X -> ([A2,X], A2+[A1,X]+2 X A2)."""
    variables = sp.symbols("x0:100")
    x = sp.Matrix(10, 10, variables)
    preserve = a2 * x - x * a2
    remove = a1 * x - x * a1 + 2 * x * a2
    equations = list(preserve) + list(remove + a2)
    coefficient, rhs = sp.linear_eq_to_matrix(equations, variables)
    return coefficient, rhs, variables, x


def main() -> None:
    e = sp.symbols("e", positive=True)
    step = calibrated_step(e)
    results = {}
    for branch in (sp.Rational(-1, 12), sp.Rational(-1, 24)):
        a2, a1 = branch_coefficients(step, e, branch)
        coefficient, rhs, variables, _ = homological_matrix(a2, a1)
        rank = coefficient.to_DM().rank()
        augmented_rank = coefficient.row_join(rhs).to_DM().rank()
        results[str(branch)] = {
            "rank_A2": a2.rank(),
            "rank_A1": a1.rank(),
            "homological_rank": rank,
            "augmented_rank": augmented_rank,
            "solution_dimension": 100 - rank if rank == augmented_rank else None,
            "compatible": rank == augmented_rank,
        }
    print(results)


if __name__ == "__main__":
    main()
