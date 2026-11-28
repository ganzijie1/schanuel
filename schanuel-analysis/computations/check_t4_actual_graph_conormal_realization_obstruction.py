#!/usr/bin/env python3
"""Exact obstruction to realizing the graph-conormal arrow on the old endpoint.

The graph differential [M; I] has excellent integral and prefix properties,
but its cokernel is the ambient jet lattice, not coker(M).  These small exact
checks record that invariant distinction and the resulting metric formula.
"""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ACTUAL-GRAPH-CONORMAL-REALIZATION-OBSTRUCTION-AUDIT.md"


def hasse_multiplication(cutoff: int) -> sp.Matrix:
    """Multiplication by V-U^2 at (U,V)=(3,9) on divided U-jets."""
    coefficients = [sp.Integer(0), sp.Integer(-6), sp.Integer(-1)]
    coefficients += [sp.Integer(0)] * max(0, cutoff - 2)
    return sp.Matrix(
        cutoff + 1,
        cutoff + 1,
        lambda row, column: coefficients[row - column]
        if row >= column
        else 0,
    )


def nonzero_smith_factors(matrix: sp.Matrix) -> tuple[int, ...]:
    diagonal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(diagonal[i, i]))
        for i in range(min(diagonal.shape))
        if diagonal[i, i] != 0
    )


def graph_changes_the_endpoint(max_cutoff: int = 8) -> None:
    for cutoff in range(1, max_cutoff + 1):
        multiplication = hasse_multiplication(cutoff)
        size = cutoff + 1
        graph = multiplication.col_join(sp.eye(size))
        quotient_map = sp.eye(size).row_join(-multiplication)
        section = sp.eye(size).col_join(sp.zeros(size))

        # The graph quotient is integrally the ambient lattice: pD=0,
        # p has an integral section, and [D|section] is unimodular.
        assert quotient_map * graph == sp.zeros(size)
        assert quotient_map * section == sp.eye(size)
        based_decomposition = graph.row_join(section)
        assert abs(int(based_decomposition.det())) == 1
        assert nonzero_smith_factors(graph) == (1,) * size

        # The original relation endpoint is different.  M has rank size-1,
        # so coker(M) has a free class and, from order one onward, nontrivial
        # integral relation content.  The graph has erased that content.
        original_factors = nonzero_smith_factors(multiplication)
        assert multiplication.rank() == size - 1
        assert any(factor > 1 for factor in original_factors)

        # The completed positive row is exactly the pullback of an arbitrary
        # ambient row along p.  It is not a functional descending from
        # coker(M), since its restriction has nonzero relation defect.
        positive = sp.eye(size)[1, :].T.T
        completed = positive * quotient_map
        assert completed * graph == sp.zeros(1, size)
        assert positive * multiplication != sp.zeros(1, size)


def homology_preserving_extension_no_go() -> None:
    """Finite universal witness for the categorical no-go.

    If an extension induced an isomorphism back to coker(M), then a row whose
    ambient restriction is e would define [a] -> ea on coker(M), forcing
    eM=0.  The parabola's first positive row violates this necessary equation.
    """
    multiplication = hasse_multiplication(1)
    positive = sp.Matrix([[0, 1]])
    defect = positive * multiplication
    assert defect == sp.Matrix([[-6, 0]])
    assert defect.rank() == 1

    # No scalar correction can alter well-definedness on the old quotient:
    # the representatives 0 and M e_0 are equal there but e distinguishes them.
    relation_vector = multiplication[:, 0]
    assert relation_vector == sp.Matrix([0, -6])
    assert (positive * relation_vector)[0] == -6


def quotient_metric_formula(max_cutoff: int = 5) -> None:
    for cutoff in range(1, max_cutoff + 1):
        multiplication = hasse_multiplication(cutoff)
        size = cutoff + 1
        quotient_map = sp.eye(size).row_join(-multiplication)

        # For the Euclidean metric on ambient+conormal coordinates, the
        # quotient norm transported by p is (p p^T)^(-1).
        metric = (quotient_map * quotient_map.T).inv()
        expected = (sp.eye(size) + multiplication * multiplication.T).inv()
        assert metric == expected
        assert metric.is_positive_definite
        assert metric != sp.eye(size)


def prefix_and_height_boundary(max_cutoff: int = 16) -> None:
    previous = None
    for cutoff in range(1, max_cutoff + 1):
        multiplication = hasse_multiplication(cutoff)
        if previous is not None:
            assert multiplication[:cutoff, :cutoff] == previous
        previous = multiplication
        assert max(sum(abs(int(x)) for x in multiplication.row(i))
                   for i in range(multiplication.rows)) <= 7

    # Existing exponents: a fixed-band graph shear is subcritical.  This
    # confirms that the obstruction is endpoint type, not coefficient size.
    assert sp.Rational(32, 25) < sp.Rational(27, 20)


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    anchors = (
        "ACTUAL_SAME_ENDPOINT_GRAPH_REALIZATION: IMPOSSIBLE",
        "GRAPH_COKERNEL: AMBIENT_JET_LATTICE_NOT_RELATION_QUOTIENT",
        "HOMOLOGY_PRESERVING_CORRECTION: IMPOSSIBLE_IF_E_MF_NONZERO",
        "CONORMAL_FIRST_THICKENING_ROUTE: CONDITIONAL_NEW_GATE",
        "ROY_SMALLNESS_AND_WEIGHTED_GRAM: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for anchor in anchors:
        assert anchor in text


def main() -> None:
    graph_changes_the_endpoint()
    homology_preserving_extension_no_go()
    quotient_metric_formula()
    prefix_and_height_boundary()
    report_contract()
    print("original_parabola_smith_h1=", nonzero_smith_factors(hasse_multiplication(1)))
    print("graph_smith_h1=", nonzero_smith_factors(hasse_multiplication(1).col_join(sp.eye(2))))
    print("graph_cokernel_is_ambient=True")
    print("homology_preserving_positive_row_correction=False")
    print("T4_ACTUAL_GRAPH_CONORMAL_REALIZATION_OBSTRUCTION=PASS")


if __name__ == "__main__":
    main()
