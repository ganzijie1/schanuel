"""Exact countermodel for automatic fixed-B3 survival in a Taylor short space."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-FIXED-B3-TAYLOR-SHORTSPACE-NOGO-AUDIT.md"
B3 = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


Monomial = tuple[int, int, int, int]
Polynomial = dict[Monomial, int]


def add_term(poly: Polynomial, monomial: Monomial, coefficient: int) -> None:
    poly[monomial] = poly.get(monomial, 0) + coefficient
    if poly[monomial] == 0:
        del poly[monomial]


def derivation(poly: Polynomial, axis: int) -> Polynomial:
    """Apply D_axis=partial_X_axis+Y_axis partial_Y_axis exactly."""

    result: Polynomial = {}
    x_index = axis
    y_index = axis + 2
    for monomial, coefficient in poly.items():
        x_degree = monomial[x_index]
        y_degree = monomial[y_index]
        if x_degree:
            lowered = list(monomial)
            lowered[x_index] -= 1
            add_term(result, tuple(lowered), coefficient * x_degree)
        if y_degree:
            add_term(result, monomial, coefficient * y_degree)
    return result


def apply_multijet(poly: Polynomial, beta: tuple[int, int]) -> Polynomial:
    result = poly
    for axis, count in enumerate(beta):
        for _ in range(count):
            result = derivation(result, axis)
    return result


def evaluate(poly: Polynomial, node: tuple[sp.Expr, sp.Expr, int, int]) -> sp.Expr:
    return sp.expand(
        sum(
            coefficient
            * node[0] ** monomial[0]
            * node[1] ** monomial[1]
            * node[2] ** monomial[2]
            * node[3] ** monomial[3]
            for monomial, coefficient in poly.items()
        )
    )


def triple_factor_column(base: Monomial, c: int) -> Polynomial:
    # (Y_1-c)^3=Y_1^3-3cY_1^2+3c^2Y_1-c^3.
    result: Polynomial = {}
    for shift, coefficient in enumerate((-c**3, 3 * c**2, -3 * c, 1)):
        monomial = (base[0], base[1], base[2] + shift, base[3])
        add_term(result, monomial, coefficient)
    return result


def monomial_column(monomial: Monomial) -> Polynomial:
    return {monomial: 1}


def lattice_basis(A: int, B: int) -> list[Monomial]:
    return list(product(range(A + 1), range(A + 1), range(B + 1), range(B + 1)))


def check_exact_six_row_annihilation() -> None:
    A, B, c = 3, 4, 3
    xi1, xi2 = sp.symbols("xi1 xi2")
    node = (xi1, xi2, c, 5)
    bases = list(product(range(A + 1), range(A + 1), range(B - 2), range(B + 1)))
    columns = [triple_factor_column(base, c) for base in bases]
    observation = sp.Matrix(
        [[evaluate(apply_multijet(column, beta), node) for column in columns] for beta in B3]
    )
    assert observation == sp.zeros(6, len(columns))

    # The same space is visible at a different exponential node.
    second_node = (xi1, xi2, 6, 5)
    assert evaluate(columns[0], second_node) == (6 - c) ** 3


def check_same_lattice_and_rank() -> None:
    A, B, c = 2, 4, 3
    ambient = lattice_basis(A, B)
    ambient_index = {monomial: index for index, monomial in enumerate(ambient)}
    bases = list(product(range(A + 1), range(A + 1), range(B - 2), range(B + 1)))
    matrix = sp.zeros(len(ambient), len(bases))
    for column_index, base in enumerate(bases):
        for monomial, coefficient in triple_factor_column(base, c).items():
            matrix[ambient_index[monomial], column_index] = coefficient
    expected_rank = (A + 1) ** 2 * (B - 2) * (B + 1)
    expected_codim = 3 * (A + 1) ** 2 * (B + 1)
    assert matrix.rank() == expected_rank
    assert len(ambient) - expected_rank == expected_codim
    assert all(value == int(value) for value in matrix)


def check_full_b3_map_is_nondegenerate() -> None:
    xi1, xi2 = sp.symbols("xi1 xi2")
    node = (xi1, xi2, 3, 5)
    low_columns = (
        (0, 0, 0, 0),
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (2, 0, 0, 0),
        (1, 1, 0, 0),
        (0, 2, 0, 0),
    )
    matrix = sp.Matrix(
        [
            [evaluate(apply_multijet(monomial_column(column), beta), node) for column in low_columns]
            for beta in B3
        ]
    )
    assert sp.factor(matrix.det()) == 4


def check_budget_and_height() -> None:
    a, b, h, k, d, u = F(6, 5), F(3, 5), F(32, 25), F(33, 50), F(1), F(27, 20)
    ambient_rank_exponent = 2 * a + 2 * b
    ideal_codim_exponent = 2 * a + b
    box_codim_exponent = 3 * u - d
    source_volume_exponent = ambient_rank_exponent + d
    target_volume_exponent = 3 * u
    assert ambient_rank_exponent == F(18, 5)
    assert ideal_codim_exponent == F(3)
    assert box_codim_exponent == F(61, 20)
    assert ideal_codim_exponent < box_codim_exponent < ambient_rank_exponent
    assert source_volume_exponent - target_volume_exponent == F(11, 20)
    assert k < b + k < u

    for c in (3, 6, 12, 24):
        factor = (-c**3, 3 * c**2, -3 * c, 1)
        assert sum(abs(value) for value in factor) == (1 + c) ** 3


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FIXED_B3_WEDGE_FOR_EVERY_TAYLOR_SHORT_SPACE:          FALSE",
        "INTEGRAL_TRIPLE_NODE_IDEAL_COUNTERSPACE:              PROVED",
        "COUNTERSPACE_USES_SAME_COEFFICIENT_LATTICE:           TRUE",
        "COUNTERSPACE_TAYLOR_BOX_EXPONENT_BUDGET:              STRICTLY_FEASIBLE",
        "NONLINEAR_SCALAR_VALUE_PRODUCTS_USED:                 FALSE",
        "PRESCRIBED_B3_SIX_VECTOR_SELECTION:                   OPEN",
        "FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL:             OPEN",
        "MULTIVARIATE_ROY_HALO_PROVIDER:                       OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_exact_six_row_annihilation()
    check_same_lattice_and_rank()
    check_full_b3_map_is_nondegenerate()
    check_budget_and_height()
    check_report_contract()
    print("T4_R2_FIXED_B3_TAYLOR_SHORTSPACE_NOGO=PASS")
    print("FIXED_B3_WEDGE_FOR_EVERY_TAYLOR_SHORT_SPACE=FALSE")
    print("INTEGRAL_TRIPLE_NODE_IDEAL_COUNTERSPACE=PROVED")
    print("COUNTERSPACE_TAYLOR_BOX_EXPONENT_BUDGET=STRICTLY_FEASIBLE")
    print("PRESCRIBED_B3_SIX_VECTOR_SELECTION=OPEN")
    print("FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
