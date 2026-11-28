"""Exact checks for the Hermite residue basis of the origin-jet kernel."""

from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_commonroy_multilevel_period_return_frame import return_data  # noqa: E402
from check_t4_growing_level_top_smith_rankone import (  # noqa: E402
    origin_matrix,
    specialization_rows,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HERMITE-RESIDUE-KERNEL-BASIS-AUDIT.md"


def residue_basis(A: int, B: int, T: int) -> sp.Matrix:
    x = sp.symbols("x")
    q = A + 1
    dimension = q * (B + 1)
    rows = []
    for degree in range(dimension - T):
        coefficients = {}
        for node in range(B + 1):
            denominator = sp.prod(
                (x - other) ** q for other in range(B + 1) if other != node
            )
            for derivative in range(q):
                coefficients[derivative, node] = sp.factor(
                    sp.diff(x**degree / denominator, x, A - derivative).subs(x, node)
                    / (sp.factorial(derivative) * sp.factorial(A - derivative))
                )
        rows.append(
            [
                coefficients[derivative, node]
                for node in range(B + 1)
                for derivative in range(q)
            ]
        )
    return sp.Matrix(rows)


def exponential_polynomial(row: sp.Matrix, A: int, B: int, order: int) -> sp.Expr:
    z = sp.symbols("z")
    expression = 0
    for node in range(B + 1):
        for derivative in range(A + 1):
            expression += (
                row[node * (A + 1) + derivative]
                * z**derivative
                * sp.exp(node * z)
            )
    return sp.series(expression, z, 0, order).removeO().expand()


def projector(kernel: sp.Matrix) -> sp.Matrix:
    return sp.simplify(kernel.T * (kernel * kernel.T).inv() * kernel)


def check_kernel_and_leading_orders() -> None:
    for A, B, T in ((1, 2, 3), (2, 2, 5), (2, 3, 8), (3, 3, 7)):
        q = A + 1
        dimension = q * (B + 1)
        residue = residue_basis(A, B, T)
        origin = sp.Matrix(origin_matrix(A, B, T))
        assert residue.shape == (dimension - T, dimension)
        assert residue * origin.T == sp.zeros(dimension - T, T)
        assert residue.rank() == dimension - T

        z = sp.symbols("z")
        for degree in range(dimension - T):
            expansion = exponential_polynomial(
                residue.row(degree), A, B, dimension + 1
            )
            leading_order = dimension - 1 - degree
            assert sp.expand(expansion).coeff(z, leading_order) == sp.Rational(
                1, sp.factorial(leading_order)
            )
            assert all(expansion.coeff(z, k) == 0 for k in range(leading_order))


def check_projector_and_return_gram_invariance() -> None:
    for A, B, T in ((1, 2, 3), (2, 2, 5), (2, 3, 8)):
        residue = residue_basis(A, B, T)
        saturated, _raw, _hnf, _primitive = return_data(A, B, T, 3)
        p_residue = projector(residue)
        p_saturated = projector(saturated)
        assert sp.simplify(p_residue - p_saturated) == sp.zeros(residue.cols)

        for c in (3, 9):
            _kernel, _raw, hnf, _primitive = return_data(A, B, T, c)
            evaluation = sp.Matrix(specialization_rows(A, B, c))
            from_residue = sp.simplify(
                hnf.inv() * evaluation * p_residue * evaluation.T * hnf.inv().T
            )
            from_saturated = sp.simplify(
                hnf.inv() * evaluation * p_saturated * evaluation.T * hnf.inv().T
            )
            assert from_residue == from_saturated


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "HERMITE RESIDUE BASIS OF ker_Q O:                  PROVED",
        "RESIDUE BASIS SIZE:                                D-T",
        "PROJECTOR FROM RESIDUE BASIS:                      EXACT",
        "RESIDUE DENOMINATORS ARE FREE IN THE LATTICE:      FALSE",
        "HERMITE_RESIDUE_CHRISTOFFEL_RECURRENCE:             OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_kernel_and_leading_orders()
    check_projector_and_return_gram_invariance()
    check_report_contract()
    print("T4_HERMITE_RESIDUE_KERNEL_BASIS=PASS")
    print("EXPLICIT_RATIONAL_KERNEL_BASIS=PROVED")
    print("PROJECTOR_AND_RETURN_GRAM_INVARIANCE=PASS")
    print("HERMITE_RESIDUE_CHRISTOFFEL_RECURRENCE=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
